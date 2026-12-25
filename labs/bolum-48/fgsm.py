"""Bölüm 48: FGSM ile kaçınma saldırısı ve aktarılabilirlik."""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.ensemble import RandomForestClassifier

X, y = load_digits(return_X_y=True)
X = X / 16.0                                          # piksel değerlerini [0, 1] aralığına getir
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)

lr = LogisticRegression(max_iter=3000).fit(X_egitim, y_egitim)
mlp = MLPClassifier(hidden_layer_sizes=(64,), max_iter=1000, random_state=0).fit(X_egitim, y_egitim)
rf = RandomForestClassifier(n_estimators=200, random_state=0).fit(X_egitim, y_egitim)

def fgsm(model, X, y, eps):
    P = model.predict_proba(X)                        # modelin olasılıkları
    Y = np.eye(10)[y]                                 # doğru etiketin "tek sıcak" gösterimi
    gradyan = (P - Y) @ model.coef_                   # kaybın girdiye göre gradyanı
    return np.clip(X + eps * np.sign(gradyan), 0, 1)  # geçerli piksel aralığında kal

print("eps   LR     MLP    RF     (örnekler YALNIZCA LR'nin gradyanıyla üretildi)")
for eps in [0, 0.05, 0.1, 0.2, 0.3]:
    X_dus = fgsm(lr, X_test, y_test, eps)
    print(f"{eps:<5} {lr.score(X_dus, y_test):.3f}  {mlp.score(X_dus, y_test):.3f}  {rf.score(X_dus, y_test):.3f}")
