import csv

output = []

total = 0
total_quantity = 0
product_count = 0

high_total = 0
middle_total = 0
low_total = 0

high_count = 0
middle_count = 0
low_count = 0

high_quantity = 0
middle_quantity = 0
low_quantity = 0

max_quantity = 0
max_product = ""

with open("products.csv", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        if len(row) < 3:            ##商品データの項目を数えて3項目未満を除外。項目が3項目あれば次へ、なければ集計せず次の商品ヘ進む。
            output.append("商品データの項目が不足しているため、このデータは集計しません。")
            continue                ##今回のデータの処理をそこで終わらせ、次のデータに進む。

        product = row[0]
        if product.strip() == "":
            output.append("商品名が空欄のため、このデータは集計しません。")
            continue                ##今回のデータの処理をそこで終わらせ、次のデータに進む。
        try:                        ##試してみる
            price = int(row[1])
            quantity = int(row[2])
        except ValueError:          ##数字に変換できない場合はエラーになるので、exceptで処理する
            output.append("価格または数量に数字以外の文字があるため、このデータは集計しません。")
            continue                ##そのデータを集計せず、次の商品へ進む。

        if price <= 0 or quantity <= 0:
            output.append("商品価格または数量が0以下のため、このデータは集計しません。")
            continue

        if quantity > max_quantity:
            max_quantity = quantity
            max_product = product

        subtotal = price * quantity

        if subtotal >= 800:
            category = "高額商品"
        elif subtotal >= 500:
            category = "中額商品"
        else:
            category = "低額商品"

        if category == "高額商品":
            high_total = high_total + subtotal
            high_count = high_count + 1
            high_quantity = high_quantity + quantity
        elif category == "中額商品":
            middle_total = middle_total + subtotal
            middle_count = middle_count + 1
            middle_quantity = middle_quantity + quantity
        else:
            low_total = low_total + subtotal
            low_count = low_count + 1
            low_quantity = low_quantity + quantity

        total = total + subtotal
        total_quantity = total_quantity + quantity
        product_count = product_count + 1

        output.append(f"{product}：{price}円 × {quantity}個 = {subtotal}円 → {category}")

    output.append("")
    output.append(f"全体の合計金額：{total:,}円")
    output.append(f"実際の商品数量：{total_quantity}個")
    output.append(f"商品データの件数：{product_count}件")

    output.append("")
    output.append(f"【分類別の合計金額】")
    output.append(f"高額商品：{high_total:,}円")
    output.append(f"中額商品：{middle_total:,}円")
    output.append(f"低額商品：{low_total:,}円")

    output.append("")
    output.append(f"【分類別の件数】")
    output.append(f"高額商品：{high_count}件")
    output.append(f"中額商品：{middle_count}件")
    output.append(f"低額商品：{low_count}件")

    output.append("")
    output.append(f"【分類別の数量】")
    output.append(f"高額商品の数量：{high_quantity}個")
    output.append(f"中額商品の数量：{middle_quantity}個")
    output.append(f"低額商品の数量：{low_quantity}個")

    output.append("")

if product_count > 0:
    average_quantity = total_quantity / product_count
    output.append(f"商品データ1件当たりの平均数量：{average_quantity:.2f}個")
    output.append("")
    output.append(f"数量が最も多い商品：{max_product}")
    output.append(f"その商品の数量：{max_quantity}個")
    output.append("")
else:
    output.append("商品データがありません。")

if total_quantity > 0:
    average_price = total / total_quantity
    output.append(f"実際の商品1個当たりの平均金額：{average_price:.2f}円")
else:
    output.append("商品数量がありません。")

output.append("")
if high_count > 0:
    high_average = high_total / high_count
    output.append(f"高額商品の平均小計：{high_average:.2f}円")
else:
    output.append(f"高額商品はありません。")

if high_count > 0:
    high_average_quantity = high_quantity / high_count
    output.append(f"高額商品1件当たりの平均数量：{high_average_quantity:.2f}個")
else:
    output.append("高額商品はありません。")

output.append("")
if middle_count > 0:
    middle_average = middle_total / middle_count
    output.append(f"中額商品の平均小計：{middle_average:.2f}円")
else:
    output.append(f"中額商品はありません。")

if middle_count > 0:
    middle_average_quantity = middle_quantity / middle_count
    output.append(f"中額商品1件当たりの平均数量：{middle_average_quantity:.2f}個")
else:
    output.append("中額商品はありません。")

output.append("")
if low_count > 0:
    low_average = low_total / low_count
    output.append(f"低額商品の平均小計：{low_average:.2f}円")
else:
    output.append("低額商品はありません。")

if low_count > 0:
    low_average_quantity = low_quantity / low_count
    output.append(f"低額商品1件当たりの平均数量：{low_average_quantity:.2f}個")
else:
    output.append("低額商品はありません。")

output.append("")
category_total = high_total + middle_total + low_total
category_quantity = high_quantity + middle_quantity + low_quantity

if category_total == total and category_quantity == total_quantity:
    output.append("[○]分類別の金額と数量が全体の集計と一致しています。")
else:
    output.append("[×]分類別の金額または数量が全体の集計と一致していません。")

result = "\n".join(output)

print(result)

with open("summary.txt", "w", encoding="utf-8") as file:
    file.write(result)