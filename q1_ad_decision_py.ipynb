{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "9TKibxH1tQ1c"
      },
      "outputs": [],
      "source": []
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "XSyr6uz0qOKM",
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "outputId": "a60f2724-ff23-48f2-9c99-b9515c1836cb"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "請輸入完整學號：d1445981\n",
            "學號： D1445981\n",
            "學號末三碼： 981 資料參數 S： 981\n",
            "=== 測試一 ===\n",
            "學號 D1445981 測試一 CTR門檻 0.02 CPA門檻 1061\n",
            "D1445981-A CTR: None CPA: None 決策: 尚無曝光\n",
            "D1445981-B CTR: 0.02 CPA: None 決策: 改落地頁\n",
            "D1445981-C CTR: 0.02 CPA: 1061.0 決策: 加碼\n",
            "D1445981-D CTR: 0.02 CPA: 530.5 決策: 加碼\n",
            "D1445981-E CTR: 0.03 CPA: 1060.0 決策: 加碼\n",
            "=== 測試二 ===\n",
            "學號 D1445981 測試二 CTR門檻 0.025 CPA門檻 1061\n",
            "D1445981-A CTR: None CPA: None 決策: 尚無曝光\n",
            "D1445981-B CTR: 0.02 CPA: None 決策: 換素材\n",
            "D1445981-C CTR: 0.02 CPA: 1061.0 決策: 換素材\n",
            "D1445981-D CTR: 0.02 CPA: 530.5 決策: 換素材\n",
            "D1445981-E CTR: 0.03 CPA: 1060.0 決策: 加碼\n"
          ]
        }
      ],
      "source": [
        "# 作業編號：HW11｜姓名：林胤妏｜學號：請於執行時輸入完整學號\n",
        "# 程式檔名：q1_ad_decision.py\n",
        "\n",
        "student_id = input(\"請輸入完整學號：\").strip().upper()\n",
        "tail = student_id[-3:]\n",
        "S = int(tail)\n",
        "print(\"學號：\", student_id)\n",
        "print(\"學號末三碼：\", tail, \"資料參數 S：\", S)\n",
        "\n",
        "# --- 測試一 ---\n",
        "N = 100 + S\n",
        "CPA_LIMIT = 80 + S\n",
        "CTR_MIN = 0.02\n",
        "ads = [\n",
        "    {\"id\": f\"{student_id}-A\", \"impressions\": 0,         \"clicks\": 0,          \"spend\": 0,                           \"orders\": 0},\n",
        "    {\"id\": f\"{student_id}-B\", \"impressions\": 100 * N,   \"clicks\": 2 * N,      \"spend\": CPA_LIMIT,                   \"orders\": 0},\n",
        "    {\"id\": f\"{student_id}-C\", \"impressions\": 100 * N,   \"clicks\": 2 * N,      \"spend\": 2 * CPA_LIMIT,               \"orders\": 2},\n",
        "    {\"id\": f\"{student_id}-D\", \"impressions\": 100 * N,   \"clicks\": N * (1 + S % 2), \"spend\": CPA_LIMIT,              \"orders\": 2},\n",
        "    {\"id\": f\"{student_id}-E\", \"impressions\": 100 * N,   \"clicks\": 3 * N,      \"spend\": 2 * CPA_LIMIT + 2 * (S % 3 - 1), \"orders\": 2},\n",
        "]\n",
        "\n",
        "print(\"=== 測試一 ===\")\n",
        "print(\"學號\", student_id, \"測試一\", \"CTR門檻\", CTR_MIN, \"CPA門檻\", CPA_LIMIT)\n",
        "for ad in ads:\n",
        "    imp = ad[\"impressions\"]\n",
        "    clk = ad[\"clicks\"]\n",
        "    spd = ad[\"spend\"]\n",
        "    ords = ad[\"orders\"]\n",
        "\n",
        "    if imp == 0:\n",
        "        ctr = None\n",
        "        cpa = None\n",
        "        decision = \"尚無曝光\"\n",
        "    else:\n",
        "        ctr = clk / imp\n",
        "        cpa = (spd / ords) if ords > 0 else None\n",
        "        if ctr >= CTR_MIN and ords > 0 and (spd / ords) <= CPA_LIMIT:\n",
        "            decision = \"加碼\"\n",
        "        elif ctr >= CTR_MIN:\n",
        "            decision = \"改落地頁\"\n",
        "        else:\n",
        "            decision = \"換素材\"\n",
        "\n",
        "    print(ad[\"id\"], \"CTR:\", ctr, \"CPA:\", cpa, \"決策:\", decision)\n",
        "\n",
        "# --- 測試二（只調整 CTR_MIN = 0.025，重新建立資料與計算） ---\n",
        "N = 100 + S\n",
        "CPA_LIMIT = 80 + S\n",
        "CTR_MIN = 0.025\n",
        "ads = [\n",
        "    {\"id\": f\"{student_id}-A\", \"impressions\": 0,         \"clicks\": 0,          \"spend\": 0,                           \"orders\": 0},\n",
        "    {\"id\": f\"{student_id}-B\", \"impressions\": 100 * N,   \"clicks\": 2 * N,      \"spend\": CPA_LIMIT,                   \"orders\": 0},\n",
        "    {\"id\": f\"{student_id}-C\", \"impressions\": 100 * N,   \"clicks\": 2 * N,      \"spend\": 2 * CPA_LIMIT,               \"orders\": 2},\n",
        "    {\"id\": f\"{student_id}-D\", \"impressions\": 100 * N,   \"clicks\": N * (1 + S % 2), \"spend\": CPA_LIMIT,              \"orders\": 2},\n",
        "    {\"id\": f\"{student_id}-E\", \"impressions\": 100 * N,   \"clicks\": 3 * N,      \"spend\": 2 * CPA_LIMIT + 2 * (S % 3 - 1), \"orders\": 2},\n",
        "]\n",
        "\n",
        "print(\"=== 測試二 ===\")\n",
        "print(\"學號\", student_id, \"測試二\", \"CTR門檻\", CTR_MIN, \"CPA門檻\", CPA_LIMIT)\n",
        "for ad in ads:\n",
        "    imp = ad[\"impressions\"]\n",
        "    clk = ad[\"clicks\"]\n",
        "    spd = ad[\"spend\"]\n",
        "    ords = ad[\"orders\"]\n",
        "\n",
        "    if imp == 0:\n",
        "        ctr = None\n",
        "        cpa = None\n",
        "        decision = \"尚無曝光\"\n",
        "    else:\n",
        "        ctr = clk / imp\n",
        "        cpa = (spd / ords) if ords > 0 else None\n",
        "        if ctr >= CTR_MIN and ords > 0 and (spd / ords) <= CPA_LIMIT:\n",
        "            decision = \"加碼\"\n",
        "        elif ctr >= CTR_MIN:\n",
        "            decision = \"改落地頁\"\n",
        "        else:\n",
        "            decision = \"換素材\"\n",
        "\n",
        "    print(ad[\"id\"], \"CTR:\", ctr, \"CPA:\", cpa, \"決策:\", decision)"
      ]
    }
  ]
}
