//! A binary Merkle tree over field elements, committed with the crate's own SHA-256.
//!
//! Leaves are the layer's evaluations; each leaf is `SHA256(value_le_bytes)`, internal
//! nodes are `SHA256(left || right)`. The number of leaves is a power of two, so the tree
//! is complete.

use diamantane::field::Field;

use crate::sha256::{sha256, sha256_pair, Digest};

/// A committed Merkle tree. Stores every level so authentication paths are cheap.
pub struct MerkleTree {
    /// `levels[0]` are the leaf hashes; the last level is the single root.
    levels: Vec<Vec<Digest>>,
}

/// Hash of a single field element leaf.
pub fn leaf_hash<F: Field>(x: F) -> Digest {
    sha256(&x.to_u64().to_le_bytes())
}

impl MerkleTree {
    /// Build a tree over `values` (length must be a power of two >= 1).
    pub fn commit<F: Field>(values: &[F]) -> MerkleTree {
        assert!(
            values.len().is_power_of_two(),
            "Merkle leaf count must be a power of two"
        );
        let leaves: Vec<Digest> = values.iter().map(|&v| leaf_hash(v)).collect();
        let mut levels = vec![leaves];
        while levels.last().unwrap().len() > 1 {
            let prev = levels.last().unwrap();
            let next: Vec<Digest> = prev
                .chunks_exact(2)
                .map(|pair| sha256_pair(&pair[0], &pair[1]))
                .collect();
            levels.push(next);
        }
        MerkleTree { levels }
    }

    /// The Merkle root (commitment).
    pub fn root(&self) -> Digest {
        self.levels.last().unwrap()[0]
    }

    /// Authentication path for leaf `index`: the sibling hash at each level, bottom-up.
    pub fn open(&self, index: usize) -> Vec<Digest> {
        let mut path = Vec::with_capacity(self.levels.len() - 1);
        let mut idx = index;
        for level in &self.levels[..self.levels.len() - 1] {
            let sibling = idx ^ 1;
            path.push(level[sibling]);
            idx >>= 1;
        }
        path
    }
}

/// Verify that `leaf` sits at position `index` under `root` given `path`.
pub fn verify_path<F: Field>(
    root: &Digest,
    index: usize,
    leaf: F,
    path: &[Digest],
) -> bool {
    let mut acc = leaf_hash(leaf);
    let mut idx = index;
    for sibling in path {
        acc = if idx & 1 == 0 {
            sha256_pair(&acc, sibling)
        } else {
            sha256_pair(sibling, &acc)
        };
        idx >>= 1;
    }
    &acc == root
}

#[cfg(test)]
mod tests {
    use super::*;
    use diamantane::field::Goldilocks;

    #[test]
    fn open_and_verify_roundtrip() {
        let n = 64;
        let vals: Vec<Goldilocks> = (0..n).map(|i| Goldilocks::from_u64(i as u64 * 7 + 3)).collect();
        let tree = MerkleTree::commit(&vals);
        let root = tree.root();
        for (i, &v) in vals.iter().enumerate() {
            let path = tree.open(i);
            assert!(verify_path(&root, i, v, &path), "verify {i}");
            // wrong value must fail
            assert!(!verify_path(&root, i, v.add(Goldilocks::one()), &path));
            // wrong index must fail
            assert!(!verify_path(&root, (i + 1) % n, v, &path) || i == n - 1);
        }
    }

    #[test]
    fn tampered_path_fails() {
        let vals: Vec<Goldilocks> = (0..16).map(|i| Goldilocks::from_u64(i as u64)).collect();
        let tree = MerkleTree::commit(&vals);
        let root = tree.root();
        let mut path = tree.open(5);
        path[0][0] ^= 0xff;
        assert!(!verify_path(&root, 5, vals[5], &path));
    }
}
