# Vẽ các hình dùng trong slide từ dữ liệu Auto MPG (UCI), 392 xe đủ thông tin.
# Chạy: python ve_hinh.py
import os, glob, numpy as np, matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from scipy import stats
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for f in glob.glob("D:/texlive/*/texmf-dist/fonts/truetype/typoland/lato/Lato-*.ttf"): fm.fontManager.addfont(f)
B, R, K, G, L = "#0062A5", "#CE1628", "#231F20", "#55585B", "#D9DDE1"
plt.rcParams.update({"font.family": ["Lato", "DejaVu Sans"], "font.size": 9, "text.color": K, "axes.labelcolor": K,
  "xtick.color": G, "ytick.color": G, "axes.edgecolor": "#A6A6A6", "axes.spines.top": False, "axes.spines.right": False,
  "axes.grid": True, "grid.color": L, "grid.linewidth": .5, "axes.axisbelow": True, "axes.titlesize": 10,
  "axes.titleweight": "bold", "pdf.fonttype": 42, "xtick.major.size": 0, "ytick.major.size": 0})
rows = [l.split("\t")[0].split() for l in open("auto-mpg.data") if l.strip()]
A = np.array([[float(v) for v in r[:8]] for r in rows if r[3] != "?"]); n = len(A); assert n == 392
y = A[:, 0]
V = [("Dung tích (in³)", A[:, 2]), ("Công suất (hp)", A[:, 3]), ("Khối lượng (lb)", A[:, 4])]
D, H, W = A[:, 2], A[:, 3], A[:, 4]
dots = dict(s=9, color=B, alpha=.45, linewidths=0)
def vn(v, d): return f"{v:.{d}f}".replace(".", ",").replace("-", "−")
def ols(x):
    b1 = ((x-x.mean())*(y-y.mean())).sum()/((x-x.mean())**2).sum(); b0 = y.mean()-b1*x.mean()
    e = y-b0-b1*x; return b0, b1, e, np.sqrt((e**2).sum()/(n-2))
def save(fig, name): fig.savefig(name+".pdf"); plt.close(fig)

# 1. Tần số quan sát và lý thuyết, khối lượng xe (Bảng 3.4)
e = np.r_[-np.inf, np.arange(2000, 4101, 300), np.inf]; s = W.std(ddof=1)
o = np.array([((W > a) & (W <= b)).sum() for a, b in zip(e, e[1:])]); t = n*np.diff(stats.norm.cdf((e-W.mean())/s))
fig, ax = plt.subplots(figsize=(3.5, 2.55), layout="constrained"); i = np.arange(9)
ax.bar(i-.2, o, .36, color=B, label="Quan sát"); ax.bar(i+.2, t, .36, color=R, label="Lý thuyết nếu chuẩn")
ax.set_xticks(i, ["≤ 2,0"]+[f"{vn(a/1000,1)}–{vn(b/1000,1)}" for a, b in zip(e[1:], e[2:-1])]+["> 4,1"], rotation=45, ha="right", fontsize=7.5)
ax.grid(axis="x", visible=False); ax.set_ylabel("Số xe"); ax.set_xlabel("Khối lượng (nghìn lb)"); ax.set_ylim(0, 92)
ax.annotate("75 so với 34,4", (0.8, 75), (1.3, 73), fontsize=8)
ax.legend(frameon=False, fontsize=8, loc="upper right", ncols=2, columnspacing=1, handlelength=1); save(fig, "tan_so_khoi_luong")

# 2. Biểu đồ phân tán
fig, ax = plt.subplots(1, 3, figsize=(6.1, 2.2), sharey=True, layout="constrained")
for a, (lab, x) in zip(ax, V):
    a.scatter(x, y, **dots); a.set_xlabel(lab); a.set_title("r = "+vn(np.corrcoef(x, y)[0, 1], 4))
ax[0].set_ylabel("mpg"); save(fig, "phan_tan")

# 3. Đường hồi quy
fig, ax = plt.subplots(1, 3, figsize=(6.1, 1.85), sharey=True, layout="constrained")
for a, (lab, x) in zip(ax, V):
    b0, b1, _, _ = ols(x); g = np.array([x.min(), x.max()])
    a.scatter(x, y, **dots); a.plot(g, b0+b1*g, color=R, lw=2); a.set_xlabel(lab)
ax[0].set_ylabel("mpg"); save(fig, "duong_hoi_quy")

# 4. Phần dư chuẩn hóa của ba mô hình đơn
fig, ax = plt.subplots(1, 3, figsize=(6.1, 2.1), sharey=True, layout="constrained")
for a, (lab, x) in zip(ax, V):
    _, _, r, sd = ols(x); a.scatter(x, r/sd, **dots); a.axhline(0, color=K, lw=1)
    for h in (-2, 2): a.axhline(h, color=G, lw=.8, ls=(0, (4, 3)))
    a.set_xlabel(lab)
ax[0].set_ylabel("Phần dư chuẩn hóa"); save(fig, "phan_du_don")

# 5. Khoảng tin cậy và khoảng dự đoán theo khối lượng
b0, b1, r, sd = ols(W); g = np.linspace(W.min(), W.max(), 200); f = b0+b1*g; q = stats.t.ppf(.975, n-2)
h = 1/n+(g-W.mean())**2/((W-W.mean())**2).sum()
fig, ax = plt.subplots(figsize=(3.5, 2.55), layout="constrained")
ax.scatter(W, y, s=7, color=B, alpha=.3, linewidths=0)
for k in (-1, 1):
    ax.plot(g, f+k*q*sd*np.sqrt(1+h), color=G, lw=1.2, ls=(0, (4, 3)))
ax.fill_between(g, f-q*sd*np.sqrt(h), f+q*sd*np.sqrt(h), color=R, alpha=.3, lw=0); ax.plot(g, f, color=R, lw=1.6)
x0 = 2803.5; h0 = 1/n+(x0-W.mean())**2/((W-W.mean())**2).sum(); p = b0+b1*x0
ax.plot([x0, x0], [p-q*sd*np.sqrt(1+h0), p+q*sd*np.sqrt(1+h0)], color=K, lw=1.3, marker="_", ms=8); ax.plot(x0, p, "o", color=K, ms=5)
ax.annotate("Xe 2803,5 lb", (x0, p+q*sd*np.sqrt(1+h0)), (3050, 38.5), fontsize=8, arrowprops=dict(arrowstyle="-", color=G, lw=.7))
ax.text(5150, 26, "Khoảng dự đoán", ha="right", fontsize=8, color=G)
ax.set_xlabel("Khối lượng (lb)"); ax.set_ylabel("mpg"); save(fig, "khoang_du_doan")

# 6. Phần dư mô hình bội
X = np.c_[np.ones(n), W, H]; b = np.linalg.lstsq(X, y, rcond=None)[0]; f = X@b; r = y-f; sd = np.sqrt((r**2).sum()/(n-3))
fig, ax = plt.subplots(1, 3, figsize=(6.1, 2.1), sharey=True, layout="constrained")
for a, (lab, x) in zip(ax, [("Giá trị ước lượng (mpg)", f), ("Khối lượng (lb)", W), ("Công suất (hp)", H)]):
    a.scatter(x, r/sd, **dots); a.axhline(0, color=K, lw=1)
    for h in (-2, 2): a.axhline(h, color=G, lw=.8, ls=(0, (4, 3)))
    a.set_xlabel(lab)
ax[0].set_ylabel("Phần dư chuẩn hóa"); save(fig, "phan_du_boi")

# 7. So sánh R²
nm = ["Công suất", "Dung tích", "Khối lượng", "Khối lượng + công suất"]
v = [np.corrcoef(H, y)[0, 1]**2, np.corrcoef(D, y)[0, 1]**2, np.corrcoef(W, y)[0, 1]**2, 1-(r**2).sum()/((y-y.mean())**2).sum()]
fig, ax = plt.subplots(figsize=(2.75, 2.2), layout="constrained")
ax.barh(nm, np.array(v)*100, .55, color=["#9DB4C6"]*3+[B]); ax.set_xlim(0, 88); ax.grid(visible=False); ax.set_xticks([])
for i, k in enumerate(v): ax.text(k*100+1.5, i, vn(k*100, 2)+"%", va="center", fontsize=8.5, fontweight="bold" if i == 3 else "normal")
for sp in ("bottom", "left"): ax.spines[sp].set_visible(False)
ax.tick_params(axis="y", colors=K, labelsize=8.5); ax.set_title("Tỷ lệ biến thiên của mpg\nđược giải thích (R²)", fontsize=9, loc="left"); save(fig, "so_sanh_r2")
