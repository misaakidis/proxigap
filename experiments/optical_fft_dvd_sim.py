#!/usr/bin/env python3
"""
Optical Fourier transform on a DVD, simulated.

Models the physical-light path (dvd_light optical bench): a written disc is a reflective
amplitude mask; coherent laser + lens => the 2-D Fourier transform of the mask at the focal
plane; a detector reads INTENSITY |FT|^2 (the power spectrum, phase lost).

Demonstrates, honestly:
  A. The physical light property: one lens = the whole 2-D FFT (exact, in the complex field).
  B. Why optics CANNOT certify: intensity-only readout |FT|^2 loses phase => NOT invertible,
     while the complex FFT IS invertible. (The phase problem = why exact NTT stays digital.)
  C. Dualization / period-finding: a periodic (grating) pattern gives |FT|^2 PEAKS at the
     reciprocal spacing => read the period optically. Resolution improves with #periods;
     with too few periods the peak is broad => can't read the period. (Scaling wall.)

Pure numpy. Writes a JSON summary; saves arrays if a scratch dir is given.
"""
import numpy as np, json, os, sys

def optical_ft(mask):
    """Physical light: far-field / lens focal plane = 2-D Fourier transform. Detector = |.|^2."""
    field = np.fft.fftshift(np.fft.fft2(mask))   # complex field at Fourier plane
    intensity = np.abs(field)**2                 # what a detector actually reads
    return field, intensity

def demoA_B(n=256, seed_pattern=None):
    # a "disc" amplitude mask (binary pit/land). Deterministic checkerboard+block pattern.
    y, x = np.mgrid[0:n, 0:n]
    mask = ((x//8 + y//8) % 2).astype(float)     # 0/1 amplitude pattern
    field, intensity = optical_ft(mask)
    # A: complex FFT is invertible (exact)
    recon_complex = np.fft.ifft2(np.fft.ifftshift(field)).real
    err_complex = np.max(np.abs(recon_complex - mask))
    # B: intensity-only (zero-phase) reconstruction => phase problem
    amp = np.sqrt(intensity)
    recon_intensity = np.fft.ifft2(np.fft.ifftshift(amp)).real
    # normalize both to [0,1] scale for a fair error
    ri = recon_intensity
    ri = (ri - ri.min())/(ri.max()-ri.min()+1e-12)
    err_intensity = np.mean(np.abs(ri - mask))   # mean abs error, normalized
    return {"n": n,
            "complex_FFT_invertible_maxerr": float(err_complex),
            "intensity_only_reconstruction_meanerr": float(err_intensity),
            "verdict": "complex FFT recovers the mask exactly; |FT|^2 (phase lost) does not"}

def demoC(n=512, periods_list=(2,4,8,16,64,256)):
    """Period-finding: 1-D grating of P periods across the aperture; read peak -> period."""
    out=[]
    for P in periods_list:
        # grating: cos^2 with P periods across n samples (amplitude mask, 1-D extended to 2-D column)
        xs = np.arange(n)
        line = 0.5*(1+np.cos(2*np.pi*P*xs/n))     # period = n/P samples
        mask = np.tile(line, (n,1))               # 2-D (constant along y)
        _, intensity = optical_ft(mask)
        # collapse to the frequency axis (row through center)
        row = intensity[n//2, :]
        # zero out the DC region to find the +order peak
        c = n//2
        row2 = row.copy(); row2[c-2:c+3] = 0
        peak = np.argmax(row2)
        freq_bins_from_center = abs(peak - c)     # this is P (the grating frequency)
        recovered_period_samples = n/max(freq_bins_from_center,1e-9)
        true_period_samples = n/P
        # peak sharpness: FWHM proxy = #bins above half-max near the peak
        halfmax = row2[peak]/2
        fwhm = int(np.sum(row2 > halfmax))
        # truthful readability: recovered period must match the true period (few periods near
        # DC fail -> the finite-aperture / scaling wall shows up here honestly).
        rel_err = abs(recovered_period_samples - true_period_samples)/true_period_samples
        out.append({"periods_P": P,
                    "true_period_samples": round(true_period_samples,3),
                    "recovered_period_samples": round(float(recovered_period_samples),3),
                    "recovered_freq_bin": int(freq_bins_from_center),
                    "peak_fwhm_bins": fwhm,
                    "rel_err": round(float(rel_err),4),
                    "readable": bool(rel_err < 0.05)})
    return out

def main():
    scratch = sys.argv[1] if len(sys.argv)>1 else "."
    res = {"demoAB_why_optics_cannot_certify": demoA_B(),
           "demoC_dualization_period_finding": demoC(),
           "notes": ["complex FFT = one lens, exact & invertible (the physical light property)",
                     "|FT|^2 detector readout loses phase => cannot invert => cannot certify",
                     "grating |FT|^2 peaks read the period (dualization); sharper with more periods",
                     "few periods => broad peak => period unreadable (finite-aperture / scaling wall)"]}
    path = os.path.join(scratch, "optical_fft_dvd_sim.json")
    with open(path,"w") as f: json.dump(res,f,indent=1)
    # human summary
    ab=res["demoAB_why_optics_cannot_certify"]
    print("=== A/B: physical light property + why it can't certify ===")
    print(f"  complex FFT (the lens) invertible, max err = {ab['complex_FFT_invertible_maxerr']:.2e}  (exact)")
    print(f"  |FT|^2 intensity-only recon mean err = {ab['intensity_only_reconstruction_meanerr']:.3f}  (phase lost => not invertible)")
    print("=== C: dualization / optical period-finding ===")
    for r in res["demoC_dualization_period_finding"]:
        print(f"  P={r['periods_P']:>4}: true period {r['true_period_samples']:>8} samples, "
              f"read {r['recovered_period_samples']:>8} (bin {r['recovered_freq_bin']}), "
              f"fwhm {r['peak_fwhm_bins']}, readable={r['readable']}")
    print(f"\nwrote {path}")

if __name__=="__main__":
    main()
