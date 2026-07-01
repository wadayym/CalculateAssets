# %% [1] ライブラリのインポート
import matplotlib.pyplot as plt

# グラフの日本語文字化けを防ぎたい場合は、以下の1行を追加で実行してください
# !pip install japanize-matplotlib
# import japanize_matplotlib 

# %% [2] 定数の設定
# ここを書き換えて、[3]以降のセルを再実行してください
N_YEAR = 30                 # シミュレーション期間（年）
CURRENT_ASSETS = 20000000   # 現在の保有金額 (例: 2000万円)
RATE = 10.0                  # 年利 (%)
ANNUAL_CONSUMPTION = 1800000 # 年間使用額 (例: 年間120万円)

# %% [3] 資産推移の計算実行
years = [0]
assets_history = [CURRENT_ASSETS]

assets = CURRENT_ASSETS
r = RATE / 100

print(f"--- シミュレーション開始 ---")
print(f"初期資産: {CURRENT_ASSETS:,.0f}円 / 年利: {RATE}% / 年間支出: {ANNUAL_CONSUMPTION:,.0f}円")

for year in range(1, N_YEAR + 1):
    # 計算式: (現在の資産 * 利息) - 年間消費
    assets = (assets * (1 + r)) - ANNUAL_CONSUMPTION
    
    # 資産がマイナスになった場合の処理
    if assets < 0:
        assets = 0
        years.append(year)
        assets_history.append(assets)
        print(f"⚠️ {year}年目に資産が底をつきました。")
        break
    
    years.append(year)
    assets_history.append(assets)

print(f"最終結果 ({len(years)-1}年後): {assets:,.0f}円")

# %% [4] グラフの描画
plt.figure(figsize=(10, 5))
plt.plot(years, assets_history, marker='o', linestyle='-', color='#2ca02c', label='Asset Balance')

# グラフの装飾
plt.title("Asset Projection Over Time")
plt.xlabel("Years")
plt.ylabel("Assets (Yen)")
plt.grid(True, linestyle='--', alpha=0.6)
plt.axhline(0, color='black', lw=1) # 0円のライン

# y軸を普通の数字表記にする（1e7などの表記を避ける）
plt.ticklabel_format(style='plain', axis='y')

# グラフの表示
plt.legend()
plt.show()
# %%
