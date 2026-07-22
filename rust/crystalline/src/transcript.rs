//! The Fiat–Shamir transcript: a SHA-256 sponge that absorbs commitments (Merkle roots
//! and per-layer Diamantane syndromes) and squeezes the verifier challenges and query
//! indices. Making the challenges a deterministic hash of everything committed so far is
//! what turns the interactive decimation tower into a non-interactive proof.

use diamantane::field::Field;

use crate::sha256::{sha256, Digest};

/// A transcript keyed by a rolling 32-byte state.
pub struct Transcript {
    state: Digest,
}

impl Transcript {
    /// Start a transcript with a domain-separating label.
    pub fn new(label: &[u8]) -> Self {
        Transcript {
            state: sha256(label),
        }
    }

    /// Absorb arbitrary bytes: `state <- SHA256(state || data)`.
    pub fn absorb(&mut self, data: &[u8]) {
        let mut buf = Vec::with_capacity(32 + data.len());
        buf.extend_from_slice(&self.state);
        buf.extend_from_slice(data);
        self.state = sha256(&buf);
    }

    /// Absorb a 32-byte digest (e.g. a Merkle root).
    pub fn absorb_digest(&mut self, d: &Digest) {
        self.absorb(d);
    }

    /// Absorb a slice of field elements (e.g. a layer's Diamantane syndrome).
    pub fn absorb_field<F: Field>(&mut self, xs: &[F]) {
        let mut buf = Vec::with_capacity(8 * xs.len());
        for x in xs {
            buf.extend_from_slice(&x.to_u64().to_le_bytes());
        }
        self.absorb(&buf);
    }

    /// Squeeze 8 fresh bytes of randomness, advancing the state.
    fn squeeze_u64(&mut self) -> u64 {
        // advance: state <- SHA256(state || "squeeze")
        let mut buf = Vec::with_capacity(40);
        buf.extend_from_slice(&self.state);
        buf.extend_from_slice(b"squeeze");
        self.state = sha256(&buf);
        u64::from_le_bytes(self.state[..8].try_into().unwrap())
    }

    /// Draw a challenge field element.
    pub fn challenge<F: Field>(&mut self) -> F {
        F::from_u64(self.squeeze_u64())
    }

    /// Draw a query index in `[0, bound)` (`bound` a power of two).
    pub fn challenge_index(&mut self, bound: usize) -> usize {
        (self.squeeze_u64() % bound as u64) as usize
    }
}
