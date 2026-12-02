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
      "source": [
        "student_id = input(\"請輸入完整學號：\").strip().upper()\n",
        "tail = student_id[-3:]\n",
        "a = int(student_id[-3])\n",
        "b = int(student_id[-2])\n",
        "c = int(student_id[-1])\n",
        "s = a + b + c\n",
        "\n",
        "\n",
        "def collect_codes(raw_codes, saved=None):\n",
        "    result = list(saved) if saved is not None else []\n",
        "    for item in raw_codes:\n",
        "        cleaned = item.strip().upper()\n",
        "        if cleaned == \"\":\n",
        "            continue\n",
        "        if cleaned not in result:\n",
        "            result.append(cleaned)\n",
        "    return result\n",
        "\n",
        "\n",
        "saved = [\"BASE\"]\n",
        "raw_a = [\" welcome\" + tail + \" \", \"vip\" + tail, \"\", \"WELCOME\" + tail, \"   \"]\n",
        "raw_b = [\" new\" + tail + \" \", \" welcome\" + tail + \" \"]\n",
        "\n",
        "activity_a = collect_codes(raw_a, saved=saved)\n",
        "activity_b = collect_codes(raw_b)\n",
        "\n",
        "print(f\"學號：{student_id}\")\n",
        "print(f\"活動A：{activity_a}\")\n",
        "print(f\"活動B：{activity_b}\")\n",
        "print(f\"原始saved：{saved}\")\n",
        "print(f\"原始raw_a：{raw_a}\")\n",
        "print(f\"空資料：{collect_codes([])}\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "l4iNvYNPw28m",
        "outputId": "6e89709c-f9d5-4ba8-f2be-946b265157c2"
      },
      "execution_count": 5,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "請輸入完整學號：D1446482\n",
            "學號：D1446482\n",
            "活動A：['BASE', 'WELCOME482', 'VIP482']\n",
            "活動B：['NEW482', 'WELCOME482']\n",
            "原始saved：['BASE']\n",
            "原始raw_a：[' welcome482 ', 'vip482', '', 'WELCOME482', '   ']\n",
            "空資料：[]\n"
          ]
        }
      ]
    }
  ]
}
