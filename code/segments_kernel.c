/* Exact Biot-Savart field (T/A) of straight segments a->b at np points.
 *
 * Same formula and same floor on h^2 as round4_checks.segments_field (the numpy reference, which the tests compare against).
 * Built on demand by fastfield.py with plain IEEE arithmetic (no -ffast-math). MU0_4PI is mu0 / (4 pi) = 1e-7.
 * p: np x 3, a: ns x 3, b: ns x 3, out: np x 3, all row-major doubles.
 */
#include <math.h>

#define MU0_4PI 1e-7

void segments_field(const double *p, long np, const double *a, const double *b, long ns, double *out)
{
#pragma omp parallel for schedule(static) if(np > 256)
    for (long i = 0; i < np; i++) {
        double bx = 0.0, by = 0.0, bz = 0.0;
        for (long s = 0; s < ns; s++) {
            const double *as = a + 3 * s, *bs = b + 3 * s;
            double dx = bs[0] - as[0], dy = bs[1] - as[1], dz = bs[2] - as[2];
            double L = sqrt(dx * dx + dy * dy + dz * dz);
            double ux = dx / L, uy = dy / L, uz = dz / L;
            double rax = p[3 * i] - as[0], ray = p[3 * i + 1] - as[1], raz = p[3 * i + 2] - as[2];
            double rbx = p[3 * i] - bs[0], rby = p[3 * i + 1] - bs[1], rbz = p[3 * i + 2] - bs[2];
            double z = rax * ux + ray * uy + raz * uz;
            double cx = uy * raz - uz * ray, cy = uz * rax - ux * raz, cz = ux * ray - uy * rax;
            double h2 = cx * cx + cy * cy + cz * cz;
            if (h2 < 1e-20) h2 = 1e-20;
            double na = sqrt(rax * rax + ray * ray + raz * raz);
            double nb = sqrt(rbx * rbx + rby * rby + rbz * rbz);
            double f = ((L - z) / nb + z / na) / h2;
            bx += cx * f;
            by += cy * f;
            bz += cz * f;
        }
        out[3 * i] = MU0_4PI * bx;
        out[3 * i + 1] = MU0_4PI * by;
        out[3 * i + 2] = MU0_4PI * bz;
    }
}
