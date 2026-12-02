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
        "def select_clicks(raw_clicks, min_clicks=10):\n",
        "    stripped = map(lambda item: item.strip(), raw_clicks)\n",
        "    non_empty = filter(None, stripped)\n",
        "    numbers = list(map(int, non_empty))\n",
        "    qualified = list(filter(lambda num: num >= min_clicks, numbers))\n",
        "    return (numbers, qualified)\n",
        "\n",
        "\n",
        "raw_clicks = [\n",
        "    str(10 + a),\n",
        "    \"0\",\n",
        "    \"\",\n",
        "    \" \" + str(5 + b) + \" \",\n",
        "    \"   \",\n",
        "    str(15 + c),\n",
        "    str(5 + b),\n",
        "]\n",
        "min_clicks = 5 + b\n",
        "\n",
        "numbers, qualified = select_clicks(raw_clicks, min_clicks)\n",
        "print(f\"學號：{student_id}\")\n",
        "print(f\"點擊門檻：{min_clicks}\")\n",
        "print(f\"清理結果：{numbers}\")\n",
        "print(f\"合格結果：{qualified}\")\n",
        "print(f\"合格筆數：{len(qualified)}\")\n",
        "print(f\"合格合計：{sum(qualified)}\")\n",
        "\n",
        "for rank, clicks_count in enumerate(sorted(qualified, reverse=True), start=1):\n",
        "    print(f\"第{rank}名：{clicks_count}次\")\n",
        "\n",
        "_, high_qualified = select_clicks(raw_clicks, 100)\n",
        "print(f\"門檻100合格結果：{high_qualified}\")\n",
        "print(f\"門檻100合格筆數：{len(high_qualified)}\")\n",
        "print(f\"門檻100合格合計：{sum(high_qualified)}\")\n",
        "if len(high_qualified) == 0:\n",
        "    print(\"無符合門檻的素材\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "TUIryfhEyH8L",
        "outputId": "46c186fb-c191-4e84-d31b-0d2420333c2d"
      },
      "execution_count": 7,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "請輸入完整學號：D1446482\n",
            "學號：D1446482\n",
            "點擊門檻：13\n",
            "清理結果：[14, 0, 13, 17, 13]\n",
            "合格結果：[14, 13, 17, 13]\n",
            "合格筆數：4\n",
            "合格合計：57\n",
            "第1名：17次\n",
            "第2名：14次\n",
            "第3名：13次\n",
            "第4名：13次\n",
            "門檻100合格結果：[]\n",
            "門檻100合格筆數：0\n",
            "門檻100合格合計：0\n",
            "無符合門檻的素材\n"
          ]
        }
      ]
    }
  ]
}
