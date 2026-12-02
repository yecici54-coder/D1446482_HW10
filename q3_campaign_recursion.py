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
        "def cumulative_spend(daily_spend, n):\n",
        "    if n == 0:\n",
        "        return 0\n",
        "    return cumulative_spend(daily_spend, n - 1) + daily_spend[n - 1]\n",
        "\n",
        "\n",
        "daily_spend = [\n",
        "    100 + 10 * a,\n",
        "    150 + 10 * b,\n",
        "    0,\n",
        "    200 + 10 * c,\n",
        "    50 + 10 * s,\n",
        "]\n",
        "n = 3 + c % 3\n",
        "\n",
        "print(f\"學號：{student_id}\")\n",
        "print(f\"每日費用：{daily_spend}\")\n",
        "print(f\"指定n：{n}\")\n",
        "print(f\"指定前{n}天累計：{cumulative_spend(daily_spend, n)}元\")\n",
        "\n",
        "for day in range(6):\n",
        "    print(f\"前{day}天：{cumulative_spend(daily_spend, day)}元\")\n",
        "\n",
        "print(f\"空資料：{cumulative_spend([], 0)}元\")\n"
      ],
      "metadata": {
        "id": "gRjrBSjzxpIy",
        "outputId": "6d9456e3-48d8-4f05-8704-2ab1631cbcc1",
        "colab": {
          "base_uri": "https://localhost:8080/"
        }
      },
      "execution_count": 6,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "請輸入完整學號：D1446482\n",
            "學號：D1446482\n",
            "每日費用：[140, 230, 0, 220, 190]\n",
            "指定n：5\n",
            "指定前5天累計：780元\n",
            "前0天：0元\n",
            "前1天：140元\n",
            "前2天：370元\n",
            "前3天：370元\n",
            "前4天：590元\n",
            "前5天：780元\n",
            "空資料：0元\n"
          ]
        }
      ]
    }
  ]
}
