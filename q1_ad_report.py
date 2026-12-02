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
      "execution_count": 1,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "a0fXWDeKu954",
        "outputId": "e2edea74-3556-4712-e682-2a7157f40687"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "請輸入完整學號：D1446482\n",
            "學號：D1446482\n",
            "CTR門檻：2.70%\n",
            "搜尋廣告：曝光=1400，點擊=70，CTR=5.00%，達標=True\n",
            "社群廣告：曝光=2000，點擊=32，CTR=1.60%，達標=False\n",
            "影音廣告：曝光=0，點擊=0，CTR=無曝光資料，達標=False\n",
            "達標廣告數：1\n",
            "預設門檻測試：(3.0, True)\n",
            "零點擊測試：(0.0, False)\n"
          ]
        }
      ],
      "source": [
        "\n",
        "student_id = input(\"請輸入完整學號：\").strip().upper()\n",
        "tail = student_id[-3:]\n",
        "a = int(student_id[-3])\n",
        "b = int(student_id[-2])\n",
        "c = int(student_id[-1])\n",
        "s = a + b + c\n",
        "\n",
        "\n",
        "def ad_report(impressions, clicks, target=3.0):\n",
        "    if impressions == 0:\n",
        "        return (None, False)\n",
        "    ctr = clicks / impressions * 100\n",
        "    passed = ctr >= target\n",
        "    return (ctr, passed)\n",
        "\n",
        "\n",
        "ads = [\n",
        "    (\"搜尋廣告\", 1000 + 100 * a, 30 + 5 * b),\n",
        "    (\"社群廣告\", 1200 + 100 * b, 24 + 4 * c),\n",
        "    (\"影音廣告\", 0, 0),\n",
        "]\n",
        "target = 2.5 + 0.1 * c\n",
        "\n",
        "print(f\"學號：{student_id}\")\n",
        "print(f\"CTR門檻：{target:.2f}%\")\n",
        "\n",
        "passed_count = 0\n",
        "for name, impressions, clicks in ads:\n",
        "    ctr, passed = ad_report(impressions, clicks, target=target)\n",
        "    if passed:\n",
        "        passed_count += 1\n",
        "    if ctr is None:\n",
        "        ctr_text = \"無曝光資料\"\n",
        "    else:\n",
        "        ctr_text = f\"{ctr:.2f}%\"\n",
        "    print(f\"{name}：曝光={impressions}，點擊={clicks}，CTR={ctr_text}，達標={passed}\")\n",
        "\n",
        "print(f\"達標廣告數：{passed_count}\")\n",
        "print(f\"預設門檻測試：{ad_report(1000, 30)}\")\n",
        "print(f\"零點擊測試：{ad_report(1000, 0)}\")"
      ]
    }
  ]
}
