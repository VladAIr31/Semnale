import numpy as np
import scipy as sp
import matplotlib.pyplot as plt 

t = np.linspace(0,1,1000)
trend = 2*t**2-5*t+4
sezon = np.sin(2*np.pi*t*20)+np.sin(2*np.pi*45*t)
zgomot = np.random.normal(0, 0.2, 1000)
T=trend+sezon+zgomot


fig,axs =plt.subplots(4,1)

axs[0].plot(t,T,color="red")
axs[0].set_title("Seria de timp")

axs[1].plot(t,trend,color="blue")
axs[1].set_title("Trend")

axs[2].plot(t,sezon,color="green")
axs[2].set_title("Sezon")

axs[3].plot(t,zgomot,color="orange")
axs[3].set_title("Zgomot")


plt.tight_layout()
plt.savefig("a.pdf")
plt.show()

T_centrat = T - np.mean(T)
autocorr_full = np.correlate(T_centrat, T_centrat, mode="full")
autocorr = autocorr_full[999:]
autocorr = autocorr/autocorr[0] #normalizam sa avem doar valori intre -1 si 1

plt.plot(autocorr)
plt.title("Vectorul de autocorelație")
plt.savefig("b.pdf")
plt.show()


p = 20            
train_end = 900   

Y = np.zeros((1000-p, p))
y_target = np.zeros(1000-p)

for i in range(p, 1000):
    Y[i - p] = T[i - p : i][::-1]   
    y_target[i - p] = T[i]          

m = train_end - p                   
Y_train, y_train = Y[:m], y_target[:m]
Y_test, y_test = Y[m:], y_target[m:]

x, _, _, _ = np.linalg.lstsq(Y_train, y_train, rcond=None)

pred_train = Y_train @ x
pred_test = Y_test @ x


plt.figure(figsize=(10, 4))
plt.plot(t, T, label="Seria originală", color="blue")
plt.plot(t[p:train_end], pred_train, label="Predicții (antrenare)", color="orange", linestyle="--")
plt.plot(t[train_end:], pred_test, label="Predicții (testare)", color="red")
plt.title(f"Model AR(p={p})")
plt.legend()
plt.savefig("c.pdf")
plt.show()


K = 50 

p_values = [2, 5, 10, 15, 20, 30, 40, 50]
m_values = [20, 40, 60, 100, 150, 200, 300, 500]

mse_grid = np.full((len(p_values), len(m_values)), np.nan)

best_mse = np.inf
best_p, best_m = None, None
best_preds = None

for idx_p, p in enumerate(p_values):
 
    Y = np.zeros((1000 - p, p))
    y_target = np.zeros(1000 - p)
    for i in range(p, 1000):
        Y[i - p] = T[i - p : i][::-1]
        y_target[i - p] = T[i]

    for idx_m, m in enumerate(m_values):
        if m < p or (m + p) > (1000 - K):
            continue

        preds = []
        trues = []

        for i in range(1000 - K, 1000):
            r = i - p  
            Y_win = Y[r - m : r]
            y_win = y_target[r - m : r]
            x, _, _, _ = np.linalg.lstsq(Y_win, y_win, rcond=None)
            y_pred = Y[r] @ x
            preds.append(y_pred)
            trues.append(y_target[r])

        preds = np.array(preds)
        trues = np.array(trues)
        mse = np.mean((trues - preds) ** 2)
        mse_grid[idx_p, idx_m] = mse

        if mse < best_mse:
            best_mse = mse
            best_p, best_m = p, m
            best_preds = preds

print(f"Cei mai buni parametri: p = {best_p}, m = {best_m} (MSE = {best_mse:.5f})")

plt.figure(figsize=(10, 4))
plt.plot(t[1000 - K:], T[1000 - K:], label="Original", color="blue")
plt.plot(t[1000 - K:], best_preds, label=f"AR optim (p={best_p}, m={best_m})", color="red", linestyle="--")
plt.legend()
plt.tight_layout()
plt.savefig("d.pdf")
plt.show()
