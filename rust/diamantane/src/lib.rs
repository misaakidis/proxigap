//! # Diamantane
//!
//! Reference implementation of the §9.1 compressor from
//! *"Information Crystals: worst-case list decoding of Reed–Solomon codes on smooth
//! domains."*
//!
//! Diamantane maps a sparse subset `M subset mu_n` of the smooth multiplicative domain to
//! its **syndrome** `E_w(M)` plus a one-byte **condensate index**, and decompresses by
//! classical syndrome decoding (Berlekamp–Massey + root finding on `mu_n`). Compression
//! is lossless exactly **above the melting curve** — while the block-free residual stays
//! within the unique-decoding budget `w`.
//!
//! Everything is generic over the [`Field`](field::Field) trait; two fields are provided,
//! Goldilocks (64-bit) and BabyBear (31-bit). Zero external dependencies.
//!
//! ## Example
//!
//! ```
//! use diamantane::field::{Field, Goldilocks};
//! use diamantane::{compress, decompress};
//!
//! let n = 256;
//! let mut indicator = vec![Goldilocks::zero(); n];
//! for &i in &[3usize, 17, 200] {
//!     indicator[i] = Goldilocks::one();
//! }
//! let compressed = compress(&indicator, 8).unwrap();
//! assert_eq!(decompress(&compressed).unwrap(), vec![3, 17, 200]);
//! ```

pub mod compress;
pub mod field;
pub mod ntt;

pub use compress::{
    berlekamp_massey, compress, decompress, log2_choose, sparse_source_bits, syndrome, Compressed,
    DiamantaneError, CONDENSATE_BLOCKS,
};
pub use field::{BabyBear, Field, Goldilocks};
pub use ntt::{horner, intt, ntt};
