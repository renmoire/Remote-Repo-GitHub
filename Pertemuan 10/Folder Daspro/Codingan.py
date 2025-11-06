import numpy as x

nilai = x.random.random_integers(70, 100, size=30)
sortz = x.sort(nilai)[::-1]
max = sortz[:5]

print("="*70, f"\nNilai asli: \n{nilai} \n\nNilai terurut: \n{sortz} \n\n5 nilai tertinggi: \n{max}\n", "="*70)