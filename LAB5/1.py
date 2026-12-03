import numpy as np 
import matplotlib.pyplot as plt
import csv
x = np.genfromtxt('Train.csv', delimiter=',')
esantioane=x[1:,0]
valori=x[1:,2]
valori_initiale=valori.copy()
#1 1/3600 hz
#2 18288
#3  1/3600/2-> 1/7200

plt.plot(esantioane, valori) 

plt.xlabel('Eșantioane')
plt.ylabel('Valori ')
plt.title('Reprezentare Eșantioane vs. Valori')
plt.savefig('1_semnal.pdf')
plt.show()
Fs = 1/3600 #hz
media=np.mean(valori)
valori=valori-media
N = len(valori)

X = np.fft.fft(valori)
X= np.abs(X / N) 

X = X[:N//2]
X[0]=0

f = Fs * np.linspace(0, N//2, N//2) / N


plt.figure()
plt.plot(f, X)
plt.xlabel('Frecvențe')
plt.ylabel('Amplitudine')
plt.title('Transformata Fourier a semnalului')
plt.savefig('1d.pdf')
plt.show()


print(f"e) Componenta continua (media): {media:.4f} -> eliminata prin scaderea mediei")

indici_top4 = np.argsort(X)[-4:][::-1]
print("\nf) Primele 4 frecvente principale din spectru:")
for idx in indici_top4:
    frecventa = f[idx]
    perioada_ore = (1 / frecventa) / 3600
    perioada_zile = perioada_ore / 24
    print(f"   k={idx}: |X| = {X[idx]:.4f}, f = {frecventa:.6e} Hz (T = {perioada_ore:.2f} ore / {perioada_zile:.2f} zile)")


plt.figure(figsize=(10, 5))
plt.plot(f, X, label='Spectrul |X(f)|/N')
plt.scatter(f[indici_top4], X[indici_top4], color='red', zorder=5, label='Top 4 vârfuri')
plt.xlabel('Frecvențe (Hz)')
plt.ylabel('Amplitudine |X(f)|/N')
plt.title('Principalele 4 frecvențe din Transformata Fourier')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('1f.pdf')
plt.show()


start_luni = 1056
durata_luna = 30 * 24
stop_luna = start_luni + durata_luna

plt.figure(figsize=(10, 5))
plt.plot(esantioane[start_luni:stop_luna], valori_initiale[start_luni:stop_luna])
plt.xlabel('Eșantioane (ore)')
plt.ylabel('Nr. mașini')
plt.title('O lună de trafic începând într-o zi de luni (eșantion 1056)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('1g.pdf')
plt.show()



valori_extinse = np.concatenate([valori_initiale, valori_initiale[::-1]])
X_complet = np.fft.fft(valori_extinse)
frecvente_complet = np.fft.fftfreq(2 * N, 1 / Fs)
f_prag = 1 / (12 * 3600)  # Hz

masca_trece_jos = np.abs(frecvente_complet) <= f_prag
X_filtrat = X_complet * masca_trece_jos
valori_filtrate = np.fft.ifft(X_filtrat).real[:N]


fig, axs = plt.subplots(2, 1, figsize=(10, 8))

axs[0].plot(esantioane, valori_initiale, alpha=0.5, label='Semnal brut')
axs[0].plot(esantioane, valori_filtrate, color='orange', linewidth=1.2, label='Semnal filtrat (T >= 12h)')
axs[0].set_title('Semnalul complet: brut vs. filtrat')
axs[0].set_xlabel('Eșantioane')
axs[0].set_ylabel('Nr. mașini')
axs[0].legend()
axs[0].grid(True, linestyle='--', alpha=0.5)

axs[1].plot(esantioane[start_luni:stop_luna], valori_initiale[start_luni:stop_luna], alpha=0.6, label='Semnal brut')
axs[1].plot(esantioane[start_luni:stop_luna], valori_filtrate[start_luni:stop_luna], color='orange', linewidth=1.8, label='Semnal filtrat (T >= 12h)')
axs[1].set_title('Detaliu pe o lună (eșantioanele 1056–1776): brut vs. filtrat')
axs[1].set_xlabel('Eșantioane')
axs[1].set_ylabel('Nr. mașini')
axs[1].legend()
axs[1].grid(True, linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('1i.pdf')
plt.show()

