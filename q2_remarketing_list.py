# 作業編號：HW11｜姓名：林胤妏｜學號：請於執行時輸入完整學號
# 程式檔名：q2_remarketing_list.py

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# --- 測試一 ---
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

print("=== 測試一 ===")
print("學號", student_id, "測試一", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    checked += 1
    i += 1

    if cid in sent_ids:
        status = "重複"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif person["unsubscribed"]:
        status = "已退訂"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif cost > remaining:
        status = "預算不足"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    else:
        remaining -= cost
        sent_ids.append(cid)
        status = "已發送"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids, "總花費:", total_spent, "剩餘預算:", remaining, "已檢查筆數:", checked, "未檢查筆數:", unchecked)

# --- 測試二（只調整 MAX_SENDS = 4，重設所有狀態） ---
BUDGET = 100 + S
MAX_SENDS = 4
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET // 2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                    "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET + 1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET - BUDGET // 2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                    "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                    "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                    "unsubscribed": False},
]

print("=== 測試二 ===")
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):
    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    cid = person["id"]
    cost = person["cost"]
    checked += 1
    i += 1

    if cid in sent_ids:
        status = "重複"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif person["unsubscribed"]:
        status = "已退訂"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    elif cost > remaining:
        status = "預算不足"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))
        continue
    else:
        remaining -= cost
        sent_ids.append(cid)
        status = "已發送"
        print(cid, "狀態:", status, "剩餘預算:", remaining, "累計成功人數:", len(sent_ids))

total_spent = BUDGET - remaining
unchecked = len(candidates) - checked
print("成功ID清單:", sent_ids, "總花費:", total_spent, "剩餘預算:", remaining, "已檢查筆數:", checked, "未檢查筆數:", unchecked)