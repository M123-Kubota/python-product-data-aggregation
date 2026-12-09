with open("summary.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

    lines = content.splitlines()

    print(content.count("高額商品"))  ##高額商品と文字で書いてある部分が何個出てくるかカウントする
    print(content.count("中額商品"))  ##中額商品と文字で書いてある部分が何個出てくるかカウントする


high_count = 0
middle_count = 0
low_count = 0

high_total = 0
middle_total = 0
low_total = 0

product_count = 0
product_total = 0

for line in lines:
    if " = " in line:
        product_count = product_count + 1

        subtotal_text = line.split(" = ")[1]
        subtotal_text = subtotal_text.split("円")[0]
        subtotal = int(subtotal_text)
        product_total = product_total + subtotal

        if "高額商品" in line:
            high_count = high_count + 1
            high_total = high_total + subtotal
        elif "中額商品" in line:
            middle_count = middle_count + 1
            middle_total = middle_total + subtotal
        else:
            low_count = low_count + 1
            low_total = low_total + subtotal
print()
print("高額商品件数：", high_count)
print("中額商品の件数：", middle_count)
print("低額商品の件数：", low_count)
print()
print(f"高額商品の合計金額：{high_total:,}円")
print(f"中額商品の合計金額：{middle_total:,}円")
print(f"低額商品の合計金額：{low_total:,}円")
print()
category_count = high_count + middle_count + low_count

if product_count == category_count:
    print("商品件数の確認：一致")
else:
    print("商品件数の確認：不一致")

print()
category_total = high_total + middle_total + low_total

difference = product_total - category_total  ##ディファレンス(差額)を計算する
print(f"金額の差額：{difference:,}円")

if difference > 0:
    print(f"商品全体の金額が{difference:,}円多くなっています。")
elif difference == 0:
    print("金額が一致しています。")
else:
    print(f"カテゴリー別の金額が{abs(difference):,}円多くなっています。")  ##abs(アブソリュート：絶対値)はマイナスをプラスに変えて数字を取り出す。

print()
if product_total == category_total:
    print("商品金額の確認：一致")
else:
    print("商品金額の確認：不一致")