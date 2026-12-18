// Round trip Int2ext(Ext2int(x)) of the two-sided transformation: how often exact, how far off, and a checksum of all outputs.
#include "Minuit2/MnParameterTransformation.h"
#include "Minuit2/MnMachinePrecision.h"
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <random>
using namespace ROOT::Minuit2;
static uint64_t bits(double x) { uint64_t u; std::memcpy(&u, &x, 8); return u; }
int main()
{
   SinParameterTransformation t; MnMachinePrecision prec;
   std::mt19937_64 rng(12345);
   struct Range { double lo, hi; } ranges[] = {{0., 10.}, {0.01, 10.}, {-5., 5.}, {0., 1.}, {-1000., 250.}, {1e-15, 1e9}};
   // region by distance to the nearer limit as a fraction of the range
   const char *names[] = {"middle half (0.067 to 0.5)", "outer part (1e-3 to 0.067)", "1e-6 to 1e-3", "1.5e-8 to 1e-6", "inside the band (< 1.5e-8)"};
   long n[5] = {0}, exact[5] = {0}; double maxulp[5] = {0}; uint64_t hashE[5] = {0}, hashI[5] = {0};
   std::uniform_real_distribution<double> u(0., 1.);
   for (auto r : ranges) {
      for (int i = 0; i < 2000000; ++i) {
         // sample the distance fraction log-uniformly from 1e-12 to 0.5, on a random side
         double f = std::pow(10., -12. + 11.699 * u(rng));
         double x = (u(rng) < 0.5) ? r.lo + f * (r.hi - r.lo) : r.hi - f * (r.hi - r.lo);
         if (!(x > r.lo && x < r.hi)) continue;
         double d = std::min(x - r.lo, r.hi - x) / (r.hi - r.lo);
         int k = d >= 0.0669873 ? 0 : d >= 1e-3 ? 1 : d >= 1e-6 ? 2 : d >= 1.4901161193847656e-08 ? 3 : 4;
         double v = t.Ext2int(x, r.hi, r.lo, prec);
         double y = t.Int2ext(v, r.hi, r.lo);
         n[k]++; if (y == x) exact[k]++;
         double ulp = std::nextafter(std::fabs(x), INFINITY) - std::fabs(x);
         if (k < 4) maxulp[k] = std::max(maxulp[k], std::fabs(y - x) / ulp);
         hashI[k] = hashI[k] * 1099511628211ull + bits(v); hashE[k] = hashE[k] * 1099511628211ull + bits(y);
      }
   }
   for (int k = 0; k < 5; ++k)
      std::printf("%-28s n=%8ld exact=%6.2f%% max_ulp=%6.1f internal=%016llx external=%016llx\n", names[k], n[k], 100. * exact[k] / n[k], maxulp[k],
                  (unsigned long long)hashI[k], (unsigned long long)hashE[k]);
   // the values of the RooFit test "EmptyData"
   std::printf("RooFit EmptyData: sigma 2 in (0.01, 10) -> %.17g ; mean 6 in (0, 10) -> %.17g\n",
               (double)t.Int2ext(t.Ext2int(2., 10., 0.01, prec), 10., 0.01), (double)t.Int2ext(t.Ext2int(6., 10., 0., prec), 10., 0.));
   return 0;
}
