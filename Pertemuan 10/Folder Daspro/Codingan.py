import numpy as x

nilai = x.random.random.uniform(70, 100, size=30)
sortz = x.sort(nilai)[::-1]
max = sortz[:5]

a = [int(isi) for isi in nilai]
b = [int(isi) for isi in sortz]
c = [int(isi) for isi in max]

print("="*70, f"\nNilai asli: \n{a} \n\nNilai terurut: \n{b} \n\n5 nilai tertinggi: \n{c}\n", "="*70)