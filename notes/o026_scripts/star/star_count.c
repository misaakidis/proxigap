/* star_count.c -- exact enumeration for the statement (star') of O026 section 157.
 *
 * Statement: the rank-84 lattice L = { v in Z^84 : sum_j v_j g^{a_j} = 0 mod r } (determinant r) has no non-zero vector in the box
 *   |v_j| <= 2 (j < 82), |v_j| <= 1 (j = 82, 83).
 * Method: depth-first Schnorr-Euchner enumeration in a reduced basis, WITHOUT heuristic pruning.  Two rigorous cuts are used:
 *   (ball)   the box lies in the ball of radius^2 330, so every projection pi_k(v) has norm^2 <= 330;
 *   (Hoelder) for v in the box and p = pi_k(v):  |p|^2 = <p, v> <= sum_j beta_j |p_j|   (beta = box half-widths),
 *             and with c = b_k^*:  |y_k| |b_k^*|^2 = |<v, b_k^*>| <= sum_j beta_j |b^*_{k,j}|.
 *   Floating point is used for the cuts with a safety margin (TOL); every leaf is re-checked in exact integer arithmetic.
 * The tree is split into jobs (prefixes of the top levels).  State = an append-only list of finished jobs, so the run can be
 * stopped (SIGINT/SIGTERM) and restarted at any time with the same command.  Findings (every lattice vector that reaches a leaf,
 * new deepest levels, slow jobs) go to a separate log.
 *
 * Build:  gcc -O3 -march=native -fopenmp -o star_count star_count.c -lm
 * Usage:  ./star_count est  basis.txt [probes]                 Knuth estimate of the tree size (no state written)
 *         ./star_count run  basis.txt outdir [threads] [jobs]  the enumeration (resumes from outdir/done.log)
 * Runtime: `est` a minute or two; `run` is long (see outdir/progress.log for the rate and the estimate).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#include <signal.h>
#include <unistd.h>
#include <omp.h>

#ifndef N
#define N 84            /* the prize lattice; other values only for the self-test (star_selftest.py) */
#endif
#define NB (N - 2)      /* coordinates bounded by 2; the last two are bounded by 1 */
#define R2 (4.0 * NB + 2.0)   /* 330 at N = 84 */
#define TOL 1e-6
static long long Bz[N][N];
static double mu[N][N], rr[N], bst[N][N], beta[N], hy[N];
static volatile sig_atomic_t stop_flag = 0;
static void on_signal(int s) { (void)s; stop_flag = 1; }

typedef struct {
    double S[N + 1][N];     /* S[k][j] = sum_{i>=k} x_i mu[i][j]  (j < k) */
    double P[N + 1][N];     /* P[k] = projection of v on span(b_k^*, ..), standard coordinates */
    double rho[N + 1];
    int x[N], allzero[N + 1];
    uint64_t nodes[N];
    uint64_t leaves;
    int minlevel;
    int floor;              /* do not descend below this level (used when generating prefixes) */
    uint64_t prefix_count;
    int *prefix_store; uint64_t prefix_cap;
    FILE *findings; int jobid;
    /* in-job checkpoint: all subtrees before the path ck_x[CK..fl-1] are complete, the one at the path is in progress */
    int ck_level, fl, resume, have_ck; int ck_x[N], resume_x[N];
    uint64_t tot, ck_tot, ck_leaves; int ck_min; double last_ck; const char *outdir;
} Ctx;

static void read_basis(const char *path) {
    FILE *f = fopen(path, "r"); if (!f) { perror(path); exit(1); }
    int c, cnt = 0; long long v; char buf[64]; int bl = 0;
    while ((c = fgetc(f)) != EOF) {
        if (c == '-' || (c >= '0' && c <= '9')) { buf[bl++] = (char)c; }
        else if (bl) { buf[bl] = 0; v = atoll(buf); bl = 0; if (cnt < N * N) Bz[cnt / N][cnt % N] = v; cnt++; }
    }
    fclose(f);
    if (cnt != N * N) { fprintf(stderr, "basis: expected %d entries, got %d\n", N * N, cnt); exit(1); }
}
static uint64_t basis_hash(void) {
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) { h ^= (uint64_t)Bz[i][j]; h *= 1099511628211ULL; }
    return h;
}
static void gso(void) {
    static long double bs[N][N], m[N][N], r[N];
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) bs[i][j] = (long double)Bz[i][j];
        for (int t = 0; t < i; t++) {
            long double d = 0; for (int j = 0; j < N; j++) d += (long double)Bz[i][j] * bs[t][j];
            m[i][t] = d / r[t];
        }
        for (int t = 0; t < i; t++) for (int j = 0; j < N; j++) bs[i][j] -= m[i][t] * bs[t][j];
        r[i] = 0; for (int j = 0; j < N; j++) r[i] += bs[i][j] * bs[i][j];
    }
    for (int j = 0; j < N; j++) beta[j] = (j < NB) ? 2.0 : 1.0;
    for (int i = 0; i < N; i++) {
        rr[i] = (double)r[i];
        long double l1 = 0;
        for (int j = 0; j < N; j++) { bst[i][j] = (double)bs[i][j]; l1 += beta[j] * fabsl(bs[i][j]); }
        hy[i] = (double)(l1 / r[i]) * (1 + TOL) + TOL;
        for (int t = 0; t < i; t++) mu[i][t] = (double)m[i][t];
    }
}

static void leaf(Ctx *c) {
    long long v[N]; int zero = 1;
    for (int j = 0; j < N; j++) v[j] = 0;
    for (int i = 0; i < N; i++) if (c->x[i]) { zero = 0; for (int j = 0; j < N; j++) v[j] += (long long)c->x[i] * Bz[i][j]; }
    if (zero) return;
    long long nn = 0; int inbox = 1;
    for (int j = 0; j < N; j++) { nn += v[j] * v[j]; if (llabs(v[j]) > (j < NB ? 2 : 1)) inbox = 0; }
    c->leaves++;
    #pragma omp critical(findings)
    {
        fprintf(c->findings, "%s job %d norm2 %lld : ", inbox ? "!!! VECTOR IN THE BOX (star' FAILS)" : "LEAF (in the ball, outside the box)", c->jobid, nn);
        for (int j = 0; j < N; j++) fprintf(c->findings, "%lld ", v[j]);
        fprintf(c->findings, "\n"); fflush(c->findings);
    }
}

static double now(void);
static void stamp(FILE *f);
static FILE *g_prog = NULL;
static void write_ck(Ctx *c) {
    char p[600], q[600]; snprintf(p, sizeof p, "%s/inflight_%d.ck", c->outdir, c->jobid); snprintf(q, sizeof q, "%s.tmp", p);
    FILE *f = fopen(q, "w"); if (!f) return;
    fprintf(f, "%d %llu %llu %d %d %d", c->jobid, (unsigned long long)c->ck_tot, (unsigned long long)c->ck_leaves, c->ck_min, c->ck_level, c->fl);
    for (int i = c->fl - 1; i >= c->ck_level; i--) fprintf(f, " %d", c->ck_x[i]);
    fprintf(f, "\n"); fclose(f); rename(q, p);
    if (g_prog && !stop_flag) {
        #pragma omp critical(prog)
        { stamp(g_prog); fprintf(g_prog, "in flight: job %d at 2^%.2f nodes (checkpoint written)\n", c->jobid, log2((double)c->ck_tot + 1)); fflush(g_prog); }
    }
}
static void rec(Ctx *c, int k) {
    double sigma = c->S[k + 1][k];
    double rem = R2 - c->rho[k + 1]; if (rem < 0) rem = 0;
    double Y = sqrt(rem / rr[k]) + TOL; if (hy[k] < Y) Y = hy[k];
    long lo = (long)ceil(-sigma - Y), hi = (long)floor(-sigma + Y);
    if (c->allzero[k + 1] && lo < 0) lo = 0;                         /* v ~ -v */
    int follow = c->resume && k >= c->ck_level;                      /* resuming: restart this level at the saved coefficient */
    if (follow) lo = c->resume_x[k];
    for (long xv = lo; xv <= hi; xv++) {
        int onpath = follow && c->resume && xv == c->resume_x[k];
        double y = (double)xv + sigma;
        double rho = c->rho[k + 1] + y * y * rr[k];
        if (rho > R2 * (1 + TOL)) continue;
        const double *pp = c->P[k + 1], *bk = bst[k]; double *pk = c->P[k];
        double hold = 0;
        for (int j = 0; j < N; j++) { double p = pp[j] + y * bk[j]; pk[j] = p; hold += beta[j] * fabs(p); }
        if (rho > hold * (1 + TOL) + TOL) continue;                  /* Hoelder cut */
        if (!onpath) { c->nodes[k]++; c->tot++; }                    /* path nodes were counted before the checkpoint */
        if (follow && !onpath) c->resume = 0;
        c->x[k] = (int)xv; c->rho[k] = rho;
        if (k < c->minlevel) c->minlevel = k;
        if (k == 0) { leaf(c); continue; }
        if (k == c->floor) {                                         /* record a prefix (levels N-1 .. floor) */
            if (c->prefix_store) {
                if (c->prefix_count < c->prefix_cap) { int *d = c->prefix_store + c->prefix_count * (uint64_t)(N - c->floor); for (int i = c->floor; i < N; i++) d[i - c->floor] = c->x[i]; }
            }
            c->prefix_count++; continue;
        }
        const double *sp = c->S[k + 1], *mk = mu[k]; double *sk = c->S[k];
        for (int j = 0; j < k; j++) sk[j] = sp[j] + (double)xv * mk[j];
        c->allzero[k] = c->allzero[k + 1] && xv == 0;
        if (k == c->ck_level) {                                      /* entering a checkpoint subtree */
            c->resume = 0;
            for (int i = c->ck_level; i < c->fl; i++) c->ck_x[i] = c->x[i];
            c->ck_tot = c->tot; c->ck_leaves = c->leaves; c->ck_min = c->minlevel; c->have_ck = 1;
            if (c->outdir) { double t = now(); if (t - c->last_ck > 300) { write_ck(c); c->last_ck = t; } }
        }
        rec(c, k - 1);
        if (stop_flag) return;
    }
}
static void ctx_init(Ctx *c) {
    memset(c, 0, sizeof *c);
    c->allzero[N] = 1; c->minlevel = N; c->floor = -1; c->ck_level = -1; c->fl = N;
}
/* replay a prefix (levels N-1 .. fl) without tests, then enumerate below it */
static void run_job(Ctx *c, const int *pre, int fl) {
    c->rho[N] = 0; c->allzero[N] = 1;
    memset(c->S[N], 0, sizeof c->S[N]); memset(c->P[N], 0, sizeof c->P[N]);
    for (int k = N - 1; k >= fl; k--) {
        int xv = pre[k - fl]; double y = xv + c->S[k + 1][k];
        c->rho[k] = c->rho[k + 1] + y * y * rr[k];
        for (int j = 0; j < N; j++) c->P[k][j] = c->P[k + 1][j] + y * bst[k][j];
        for (int j = 0; j < k; j++) c->S[k][j] = c->S[k + 1][j] + xv * mu[k][j];
        c->allzero[k] = c->allzero[k + 1] && xv == 0; c->x[k] = xv;
    }
    c->floor = -1;
    rec(c, fl - 1);
}

/* ---- Knuth's estimator: random descents, weight = product of branching factors ---- */
static uint64_t rng_s[2];
static uint64_t rng(void) { uint64_t a = rng_s[0], b = rng_s[1]; rng_s[0] = b; a ^= a << 23; rng_s[1] = a ^ b ^ (a >> 17) ^ (b >> 26); return rng_s[1] + b; }
static void estimate(long probes, double *lvl, double *total, double *leaves_est) {
    Ctx *c = malloc(sizeof *c); long cand[4096]; double crho[4096];
    for (int k = 0; k < N; k++) lvl[k] = 0;
    *leaves_est = 0;
    rng_s[0] = 0x9E3779B97F4A7C15ULL; rng_s[1] = 0xD1B54A32D192ED03ULL;
    for (long t = 0; t < probes; t++) {
        ctx_init(c); double wgt = 1.0;
        for (int k = N - 1; k >= 0; k--) {
            double sigma = c->S[k + 1][k], rem = R2 - c->rho[k + 1]; if (rem < 0) rem = 0;
            double Y = sqrt(rem / rr[k]) + TOL; if (hy[k] < Y) Y = hy[k];
            long lo = (long)ceil(-sigma - Y), hi = (long)floor(-sigma + Y); if (c->allzero[k + 1] && lo < 0) lo = 0;
            int m = 0;
            for (long xv = lo; xv <= hi && m < 4096; xv++) {
                double y = xv + sigma, rho = c->rho[k + 1] + y * y * rr[k]; if (rho > R2 * (1 + TOL)) continue;
                double hold = 0; for (int j = 0; j < N; j++) hold += beta[j] * fabs(c->P[k + 1][j] + y * bst[k][j]);
                if (rho > hold * (1 + TOL) + TOL) continue;
                cand[m] = xv; crho[m] = rho; m++;
            }
            if (!m) break;
            wgt *= m; lvl[k] += wgt;
            int pick = (int)(rng() % (uint64_t)m); long xv = cand[pick]; double y = xv + sigma;
            c->rho[k] = crho[pick]; c->x[k] = (int)xv;
            for (int j = 0; j < N; j++) c->P[k][j] = c->P[k + 1][j] + y * bst[k][j];
            for (int j = 0; j < k; j++) c->S[k][j] = c->S[k + 1][j] + xv * mu[k][j];
            c->allzero[k] = c->allzero[k + 1] && xv == 0;
            if (k == 0) *leaves_est += wgt;
        }
    }
    *total = 0; for (int k = 0; k < N; k++) { lvl[k] /= probes; *total += lvl[k]; }
    *leaves_est /= probes; free(c);
}

static double now(void) { struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts); return ts.tv_sec + 1e-9 * ts.tv_nsec; }
static void stamp(FILE *f) { time_t t = time(NULL); char b[32]; strftime(b, sizeof b, "%Y-%m-%d %H:%M:%S", localtime(&t)); fprintf(f, "%s  ", b); }

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s est basis.txt [probes] | run basis.txt outdir [threads] [jobs]\n", argv[0]); return 1; }
    read_basis(argv[2]); gso();
    double gmin = 1e300, gmax = 0; for (int i = 0; i < N; i++) { double g = sqrt(rr[i]); if (g < gmin) gmin = g; if (g > gmax) gmax = g; }
    if (!strcmp(argv[1], "est")) {
        long probes = argc > 3 ? atol(argv[3]) : 200000; double lvl[N], tot, le;
        double t0 = now(); estimate(probes, lvl, &tot, &le);
        printf("basis hash %016llx  |b1| %.2f  GS min %.2f max %.2f\n", (unsigned long long)basis_hash(), sqrt(rr[0]), gmin, gmax);
        printf("Knuth estimate, %ld probes, %.0f s: total nodes ~ 2^%.2f ; expected leaves ~ %.3g\n", probes, now() - t0, log2(tot), le);
        int pk = 0; for (int k = 0; k < N; k++) if (lvl[k] > lvl[pk]) pk = k;
        printf("peak level %d (2^%.2f nodes); levels N-1..: ", pk, log2(lvl[pk]));
        for (int k = N - 1; k >= 0; k -= 6) printf("[%d] 2^%.1f ", k, lvl[k] > 0 ? log2(lvl[k]) : -1.0);
        printf("\n"); return 0;
    }
    const char *out = argv[3]; int threads = argc > 4 ? atoi(argv[4]) : 4; long target = argc > 5 ? atol(argv[5]) : 300000;
    char path[512]; FILE *prog, *findings, *done;
    snprintf(path, sizeof path, "mkdir -p %s", out); if (system(path)) return 1;
    snprintf(path, sizeof path, "%s/progress.log", out); prog = fopen(path, "a");
    snprintf(path, sizeof path, "%s/findings.log", out); findings = fopen(path, "a");
    signal(SIGINT, on_signal); signal(SIGTERM, on_signal);
    uint64_t bh = basis_hash();
    /* choose the split level: first level (from the top) with at least `target` surviving prefixes */
    Ctx *c0 = malloc(sizeof *c0); int fl = N - 1; uint64_t cnt = 0;
    for (fl = N - 1; fl >= 1; fl--) { ctx_init(c0); c0->floor = fl; rec(c0, N - 1); cnt = c0->prefix_count; if ((long)cnt >= target || fl == 1) break; }
    int plen = N - fl; int *store = malloc(sizeof(int) * cnt * (uint64_t)plen);
    ctx_init(c0); c0->floor = fl; c0->prefix_store = store; c0->prefix_cap = cnt; rec(c0, N - 1);
    uint64_t topnodes = 0; for (int k = fl; k < N; k++) topnodes += c0->nodes[k];
    /* resume */
    unsigned char *isdone = calloc(cnt, 1); uint64_t ndone = 0, nodes_done = 0, leaves_done = 0;
    snprintf(path, sizeof path, "%s/done.log", out); done = fopen(path, "a+"); rewind(done);
    { char line[256]; uint64_t h, fl2, c2;
      if (fgets(line, sizeof line, done)) {
          if (sscanf(line, "H %llx %llu %llu", (unsigned long long *)&h, (unsigned long long *)&fl2, (unsigned long long *)&c2) != 3 || h != bh || (int)fl2 != fl || c2 != cnt) { fprintf(stderr, "done.log belongs to a different basis/split; use another outdir\n"); return 1; }
          long j; unsigned long long nd, lv; int ml; double sec;
          while (fgets(line, sizeof line, done)) if (sscanf(line, "J %ld %llu %llu %d %lf", &j, &nd, &lv, &ml, &sec) == 5 && j >= 0 && (uint64_t)j < cnt && !isdone[j]) { isdone[j] = 1; ndone++; nodes_done += nd; leaves_done += lv; }
      } else { fprintf(done, "H %016llx %d %llu\n", (unsigned long long)bh, fl, (unsigned long long)cnt); fflush(done); }
      fseek(done, 0, SEEK_END); }
    double lvl[N], est_total, est_leaves; estimate(100000, lvl, &est_total, &est_leaves);
    stamp(prog); fprintf(prog, "START basis %016llx |b1| %.2f GSmin %.2f ; split level %d, %llu jobs (%llu already done, %llu nodes) ; top nodes %llu ; threads %d ; Knuth estimate 2^%.2f nodes, %.3g leaves expected\n",
        (unsigned long long)bh, sqrt(rr[0]), gmin, fl, (unsigned long long)cnt, (unsigned long long)ndone, (unsigned long long)nodes_done, (unsigned long long)topnodes, threads, log2(est_total), est_leaves);
    fflush(prog); g_prog = prog;
    double t0 = now(), tlast = t0; uint64_t nodes_run = 0; int gmin_level = N;
    omp_set_num_threads(threads);
    #pragma omp parallel
    {
        Ctx *c = malloc(sizeof *c);
        #pragma omp for schedule(dynamic, 1)
        for (long j = 0; j < (long)cnt; j++) {
            if (isdone[j] || stop_flag) continue;
            ctx_init(c); c->findings = findings; c->jobid = (int)j; c->outdir = out; c->fl = fl; c->ck_level = fl - 9 > 1 ? fl - 9 : -1; c->last_ck = now();
            char ckp[600]; snprintf(ckp, sizeof ckp, "%s/inflight_%ld.ck", out, j);
            { FILE *cf = fopen(ckp, "r"); int jj, mn, ckl, fl2; unsigned long long a, b;
              if (cf) { if (fscanf(cf, "%d %llu %llu %d %d %d", &jj, &a, &b, &mn, &ckl, &fl2) == 6 && jj == (int)j && ckl == c->ck_level && fl2 == fl) {
                            int ok = 1; for (int i = fl - 1; i >= ckl; i--) if (fscanf(cf, "%d", &c->resume_x[i]) != 1) ok = 0;
                            if (ok) { c->resume = 1; c->tot = a; c->leaves = b; c->minlevel = mn; } }
                        fclose(cf); } }
            double tj = now(); run_job(c, store + (uint64_t)j * plen, fl);
            if (stop_flag) { if (c->have_ck) write_ck(c); continue; }   /* interrupted: not recorded as done; resumes from the checkpoint */
            uint64_t nd = c->tot;
            double sec = now() - tj; remove(ckp);
            #pragma omp critical(state)
            {
                fprintf(done, "J %ld %llu %llu %d %.2f\n", j, (unsigned long long)nd, (unsigned long long)c->leaves, c->minlevel, sec); fflush(done);
                isdone[j] = 1; ndone++; nodes_done += nd; nodes_run += nd; leaves_done += c->leaves;
                if (c->minlevel < gmin_level) { gmin_level = c->minlevel;
                    #pragma omp critical(findings)
                    { stamp(findings); fprintf(findings, "new deepest level %d reached in job %ld (%llu nodes)\n", gmin_level, j, (unsigned long long)nd); fflush(findings); } }
                if (sec > 600) {
                    #pragma omp critical(findings)
                    { stamp(findings); fprintf(findings, "slow job %ld: %.0f s, %llu nodes, deepest level %d\n", j, sec, (unsigned long long)nd, c->minlevel); fflush(findings); } }
                double t = now();
                if (t - tlast > 60) {
                    #pragma omp critical(prog)
                    {
                    double rate = nodes_run / (t - t0), remain = est_total - nodes_done; if (remain < 0) remain = 0;
                    stamp(prog); fprintf(prog, "jobs %llu/%llu (%.3f%%)  nodes 2^%.2f of ~2^%.2f  rate %.2e/s  leaves %llu  deepest level %d  ETA(by nodes) %.1f h\n",
                        (unsigned long long)ndone, (unsigned long long)cnt, 100.0 * ndone / cnt, log2((double)nodes_done + 1), log2(est_total), rate, (unsigned long long)leaves_done, gmin_level, rate > 0 ? remain / rate / 3600 : -1.0);
                    fflush(prog); fsync(fileno(done)); tlast = t;
                    char sp[512]; snprintf(sp, sizeof sp, "%s/status.json", out); FILE *s = fopen(sp, "w");
                    if (s) { fprintf(s, "{\"jobs_done\": %llu, \"jobs_total\": %llu, \"nodes_done\": %llu, \"est_total_nodes_log2\": %.2f, \"leaves\": %llu, \"deepest_level\": %d, \"rate_nodes_per_s\": %.3e, \"threads\": %d, \"split_level\": %d, \"basis_hash\": \"%016llx\"}\n",
                        (unsigned long long)ndone, (unsigned long long)cnt, (unsigned long long)nodes_done, log2(est_total), (unsigned long long)leaves_done, gmin_level, rate, threads, fl, (unsigned long long)bh); fclose(s); }
                    }
                }
            }
        }
        free(c);
    }
    stamp(prog);
    if (ndone == cnt) fprintf(prog, "COMPLETE: all %llu jobs done; %llu nodes below the split + %llu above; non-zero lattice vectors reaching a leaf: %llu (see findings.log). If none of them is in the box, (star') holds for this lattice.\n",
        (unsigned long long)cnt, (unsigned long long)nodes_done, (unsigned long long)topnodes, (unsigned long long)leaves_done);
    else fprintf(prog, "STOPPED: %llu/%llu jobs done, %llu nodes; restart with the same command to resume.\n", (unsigned long long)ndone, (unsigned long long)cnt, (unsigned long long)nodes_done);
    fclose(prog); fclose(findings); fclose(done);
    return 0;
}
