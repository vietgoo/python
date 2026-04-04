{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMoukhKp822WHNKpzoaiXmT",
      "include_colab_link": true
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
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/vietgoo/python/blob/main/py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "UEc8GVp219T5",
        "outputId": "fd2d8136-8258-45cc-dcae-22dcef6fa3f6"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 10\n",
            "Nhập số b: 20\n",
            "Tổng: 30.0\n",
            "Hiệu: -10.0\n",
            "Tích: 200.0\n",
            "Thương: 0.5\n"
          ]
        }
      ],
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "\n",
        "tong = a + b\n",
        "hieu = a - b\n",
        "tich = a * b\n",
        "\n",
        "if b != 0:\n",
        "    thuong = a / b\n",
        "else:\n",
        "    thuong = \"Không thể chia cho 0\"\n",
        "print(\"Tổng:\", tong)\n",
        "print(\"Hiệu:\", hieu)\n",
        "print(\"Tích:\", tich)\n",
        "print(\"Thương:\", thuong)"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = \"Hello World\"\n",
        "result = a[2:5]\n",
        "print(result)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "3yl0Zbn33T6x",
        "outputId": "d99b2483-d55c-43df-9788-eff2681e2b2a"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "llo\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "a = \" Hello World \"\n",
        "a = a.strip()\n",
        "a_upper = a.upper()\n",
        "a_lower = a.lower()\n",
        "a_replace = a.replace(\"H\", \"J\")\n",
        "a, a_upper, a_lower, a_replace"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "k1ZmZ86k50jB",
        "outputId": "58635844-78ad-4a1c-fbb9-e4d73b53f58e"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "('Hello World', 'HELLO WORLD', 'hello world', 'Jello World')"
            ]
          },
          "metadata": {},
          "execution_count": 32
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "if a > b:\n",
        "    print(\"Hello World!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "vKnkyRZA7V3x",
        "outputId": "0c76f8d8-b2e7-4ed9-89a7-bd4dcd65f637"
      },
      "execution_count": null,
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": [
            "Nhập số a: 5\n",
            "Nhập số b: 10\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "if a == b:\n",
        "  print(\"Yes\")\n",
        "else:\n",
        "  print(\"No\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "Ai-xQasf7ouo",
        "outputId": "86d9e666-c1d4-4dd6-a6c2-101eb13059ff"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 10\n",
            "Nhập số b: 20\n",
            "No\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "if a == b:\n",
        "  print(\"1\")\n",
        "elif a > b:\n",
        "  print(\"2\")\n",
        "else:\n",
        "  print(\"3\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "XRv0OYeM78Eo",
        "outputId": "df4c8126-df7d-401d-e3ae-789be113a446"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 1\n",
            "Nhập số b: 2\n",
            "3\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "d = float(input(\"Nhập số d: \"))\n",
        "if a == b and b == d:\n",
        "  print(\"Hello World!\")\n",
        "\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "uOBmNPtQ9Wlg",
        "outputId": "89ebe3cd-3d3e-4b25-e30d-0e857f679b94"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 1\n",
            "Nhập số b: 1\n",
            "Nhập số d: 1\n",
            "Hello World!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "c = float(input(\"Nhập số c: \"))\n",
        "d = float(input(\"Nhập số d: \"))\n",
        "if a == b or c == d:\n",
        "  print(\"Hello World!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "2ocPsOr2-l05",
        "outputId": "45ad7bcc-1b67-440e-e176-c14c81499be0"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 1\n",
            "Nhập số b: 2\n",
            "Nhập số c: 3\n",
            "Nhập số d: 3\n",
            "Hello World!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "'Yes' if a > b else 'No'"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 70
        },
        "id": "kK7F_5ty_MDB",
        "outputId": "ee65edca-347d-4d89-fa0c-772d8df7f041"
      },
      "execution_count": null,
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": [
            "Nhập số a: 1\n",
            "Nhập số b: 2\n"
          ]
        },
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "'No'"
            ],
            "application/vnd.google.colaboratory.intrinsic+json": {
              "type": "string"
            }
          },
          "metadata": {},
          "execution_count": 42
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "a = float(input(\"Nhập số a: \"))\n",
        "b = float(input(\"Nhập số b: \"))\n",
        "print(\"A\") if a > b else print(\"=\") if a == b else print(\"B\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "TZfFP2_4_daY",
        "outputId": "f667a7dc-0298-4447-e4cb-98023279fa2b"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số a: 02\n",
            "Nhập số b: 10\n",
            "B\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "n = int(input(\"Nhập số n: \"))\n",
        "a = list(range(1, n+1))\n",
        "b = [x for x in a if x % 2 == 0]\n",
        "a, b"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "7A5dnRUGAqdQ",
        "outputId": "2ec12194-4cf0-463a-ce50-fc048405458e"
      },
      "execution_count": null,
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": [
            "Nhập số n: 10\n"
          ]
        },
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 4, 6, 8, 10])"
            ]
          },
          "metadata": {},
          "execution_count": 69
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "Tong = sum(x for x in range(1000) if x % 3 == 0 or x % 5 == 0)\n",
        "Tong"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "3kEP9rCtBAgB",
        "outputId": "c364edb3-e2a7-48e9-cd3f-8529cf4e0473"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "233168"
            ]
          },
          "metadata": {},
          "execution_count": 67
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "\n",
        "a = list(map(int, input(\"Nhập mảng a: \").split()))\n",
        "b = list(map(int, input(\"Nhập mảng b: \").split()))\n",
        "\n",
        "def merge_sum_arrays(a, b):\n",
        "    result = []\n",
        "    n = max(len(a), len(b))\n",
        "    for i in range(n):\n",
        "        if i < len(a) and i < len(b):\n",
        "            result.append(a[i] + b[i])\n",
        "        elif i < len(a):\n",
        "            result.append(a[i])\n",
        "        elif i < len(b):\n",
        "            result.append(b[i])\n",
        "    return result\n",
        "merged = merge_sum_arrays(a, b)\n",
        "merged"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "GMJzaeLaBrJA",
        "outputId": "f4449bc3-f611-4d44-bd20-15610613311d"
      },
      "execution_count": null,
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": [
            "Nhập mảng a: 23\n",
            "Nhập mảng b: 78\n"
          ]
        },
        {
          "output_type": "execute_result",
          "data": {
            "text/plain": [
              "[101]"
            ]
          },
          "metadata": {},
          "execution_count": 85
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "import random\n",
        "\n",
        "def create_random_matrix(m, n, low=1, high=100):\n",
        "    return [[random.randint(low, high) for _ in range(n)] for _ in range(m)]\n",
        "\n",
        "def get_row(matrix, k):\n",
        "    return matrix[k]\n",
        "def get_column(matrix, k):\n",
        "    return [row[k] for row in matrix]\n",
        "def row_max_sum(matrix):\n",
        "    sums = [sum(row) for row in matrix]\n",
        "    max_sum = max(sums)\n",
        "    index = sums.index(max_sum)\n",
        "    return index, max_sum\n",
        "\n",
        "def column_min_product(matrix):\n",
        "    n = len(matrix[0])\n",
        "    products = []\n",
        "    for j in range(n):\n",
        "        prod = 1\n",
        "        for i in range(len(matrix)):\n",
        "            prod *= matrix[i][j]\n",
        "        products.append(prod)\n",
        "    min_prod = min(products)\n",
        "    index = products.index(min_prod)\n",
        "    return index, min_prod\n",
        "\n",
        "\n",
        "def even_row_odd_col(matrix):\n",
        "    result = []\n",
        "    for i in range(len(matrix)):\n",
        "        if i % 2 == 0:\n",
        "            for j in range(len(matrix[0])):\n",
        "                if j % 2 == 1:\n",
        "                    result.append(matrix[i][j])\n",
        "    return result\n",
        "\n",
        "def avg_even_in_odd_rows(matrix):\n",
        "    values = []\n",
        "    for i in range(len(matrix)):\n",
        "        if i % 2 == 1:\n",
        "            for val in matrix[i]:\n",
        "                if val % 2 == 0:\n",
        "                    values.append(val)\n",
        "    return sum(values)/len(values) if values else 0\n",
        "\n",
        "def avg_border(matrix):\n",
        "    m, n = len(matrix), len(matrix[0])\n",
        "    border_values = []\n",
        "    for i in range(m):\n",
        "        for j in range(n):\n",
        "            if i == 0 or i == m-1 or j == 0 or j == n-1:\n",
        "                border_values.append(matrix[i][j])\n",
        "    return sum(border_values)/len(border_values)\n",
        "\n",
        "def avg_non_border(matrix):\n",
        "    m, n = len(matrix), len(matrix[0])\n",
        "    inner_values = []\n",
        "    for i in range(1, m-1):\n",
        "        for j in range(1, n-1):\n",
        "            inner_values.append(matrix[i][j])\n",
        "    return sum(inner_values)/len(inner_values) if inner_values else 0\n",
        "\n",
        "m = int(input(\"Nhập số m: \"))\n",
        "n = int(input(\"Nhập số n: \"))\n",
        "a = create_random_matrix(m, n)\n",
        "print(\"Mảng a:\")\n",
        "for row in a:\n",
        "    print(row)\n",
        "\n",
        "print(\"\\nDòng k=2:\", get_row(a, 2))\n",
        "print(\"Cột k=3:\", get_column(a, 3))\n",
        "print(\"Dòng có tổng lớn nhất:\", row_max_sum(a))\n",
        "print(\"Cột có tích nhỏ nhất:\", column_min_product(a))\n",
        "print(\"Phần tử dòng chẵn cột lẻ:\", even_row_odd_col(a))\n",
        "print(\"Trung bình cộng các phần tử chẵn dòng lẻ:\", avg_even_in_odd_rows(a))\n",
        "print(\"Trung bình cộng các phần tử biên:\", avg_border(a))\n",
        "print(\"Trung bình cộng các phần tử không biên:\", avg_non_border(a))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "eq7suaJWDMPh",
        "outputId": "6b0a29f8-d818-401e-a39d-4f44b46c5cc6"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số m: 10\n",
            "Nhập số n: 10\n",
            "Mảng a:\n",
            "[34, 94, 73, 93, 45, 72, 88, 48, 27, 91]\n",
            "[68, 52, 1, 17, 67, 55, 51, 76, 54, 22]\n",
            "[28, 23, 25, 69, 3, 82, 73, 44, 28, 91]\n",
            "[39, 95, 60, 75, 97, 6, 9, 79, 47, 86]\n",
            "[48, 38, 95, 3, 26, 53, 72, 59, 17, 78]\n",
            "[3, 1, 23, 94, 96, 30, 19, 70, 27, 46]\n",
            "[28, 31, 20, 14, 80, 13, 95, 64, 51, 14]\n",
            "[68, 97, 36, 92, 26, 17, 11, 94, 1, 36]\n",
            "[15, 39, 81, 6, 71, 58, 32, 45, 23, 48]\n",
            "[24, 18, 95, 60, 27, 78, 58, 3, 12, 37]\n",
            "\n",
            "Dòng k=2: [28, 23, 25, 69, 3, 82, 73, 44, 28, 91]\n",
            "Cột k=3: [93, 17, 69, 75, 3, 94, 14, 92, 6, 60]\n",
            "Dòng có tổng lớn nhất: (0, 665)\n",
            "Cột có tích nhỏ nhất: (8, 12396679035552)\n",
            "Phần tử dòng chẵn cột lẻ: [94, 93, 72, 48, 91, 23, 69, 82, 44, 91, 38, 3, 53, 59, 78, 31, 14, 13, 64, 14, 39, 6, 58, 45, 48]\n",
            "Trung bình cộng các phần tử chẵn dòng lẻ: 54.48\n",
            "Trung bình cộng các phần tử biên: 49.861111111111114\n",
            "Trung bình cộng các phần tử không biên: 47.0\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "from dataclasses import dataclass\n",
        "\n",
        "@dataclass\n",
        "class SINHVIEN:\n",
        "    ma_sv: str\n",
        "    ten: str\n",
        "    nam_sinh: int\n",
        "    diem_tb: float\n",
        "\n",
        "n = int(input(\"Nhập số sinh viên n: \"))\n",
        "sv_list = []\n",
        "\n",
        "for i in range(n):\n",
        "    print(f\"\\nSinh viên {i+1}:\")\n",
        "    ma_sv = input(\"Mã sinh viên (10 ký tự): \")\n",
        "    ten = input(\"Tên (tối đa 20 ký tự): \")\n",
        "    nam_sinh = int(input(\"Năm sinh: \"))\n",
        "    diem_tb = float(input(\"Điểm trung bình: \"))\n",
        "    sv = SINHVIEN(ma_sv, ten, nam_sinh, diem_tb)\n",
        "    sv_list.append(sv)\n",
        "\n",
        "def count_pass(sv_list):\n",
        "    return sum(1 for sv in sv_list if sv.diem_tb >= 5)\n",
        "\n",
        "def students_20_years_old(sv_list, current_year):\n",
        "    return [sv for sv in sv_list if current_year - sv.nam_sinh == 20]\n",
        "\n",
        "def count_dh_students(sv_list):\n",
        "    return sum(1 for sv in sv_list if sv.ma_sv[2:4] == \"DH\")\n",
        "\n",
        "def count_name_lan(sv_list):\n",
        "    return sum(1 for sv in sv_list if sv.ten.strip().split()[-1] == \"Lan\")\n",
        "\n",
        "def count_lastname_phan(sv_list):\n",
        "    return sum(1 for sv in sv_list if sv.ten.strip().split()[0] == \"Phan\")\n",
        "\n",
        "current_year = 2026\n",
        "print(\"\\n--- Kết quả ---\")\n",
        "print(\"Số sinh viên đủ điều kiện lên lớp:\", count_pass(sv_list))\n",
        "print(\"Danh sách sinh viên đủ 20 tuổi:\")\n",
        "for sv in students_20_years_old(sv_list, current_year):\n",
        "   print(sv)\n",
        "print(\"Số sinh viên hệ đại học:\", count_dh_students(sv_list))\n",
        "print(\"Số sinh viên có tên 'Lan':\", count_name_lan(sv_list))\n",
        "print(\"Số sinh viên có họ 'Phan':\", count_lastname_phan(sv_list))"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "l5toE-xsG4Gg",
        "outputId": "c6232450-8d7a-434f-9117-a1075ee6d060"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Nhập số sinh viên n: 3\n",
            "\n",
            "Sinh viên 1:\n",
            "Mã sinh viên (10 ký tự): 01DH00001\n",
            "Tên (tối đa 20 ký tự): fadf\n",
            "Năm sinh: 2000\n",
            "Điểm trung bình: 9\n",
            "\n",
            "Sinh viên 2:\n",
            "Mã sinh viên (10 ký tự): 02DH00203\n",
            "Tên (tối đa 20 ký tự): adfa\n",
            "Năm sinh: 2006\n",
            "Điểm trung bình: 9\n",
            "\n",
            "Sinh viên 3:\n",
            "Mã sinh viên (10 ký tự): 3543444\n",
            "Tên (tối đa 20 ký tự): sfaadf\n",
            "Năm sinh: 4234\n",
            "Điểm trung bình: 10\n",
            "\n",
            "--- Kết quả ---\n",
            "Số sinh viên đủ điều kiện lên lớp: 3\n",
            "Danh sách sinh viên đủ 20 tuổi:\n",
            "[SINHVIEN(ma_sv='01DH00001', ten='fadf', nam_sinh=2000, diem_tb=9.0), SINHVIEN(ma_sv='02DH00203', ten='adfa', nam_sinh=2006, diem_tb=9.0), SINHVIEN(ma_sv='3543444', ten='sfaadf', nam_sinh=4234, diem_tb=10.0)]\n",
            "2026\n",
            "Số sinh viên hệ đại học: 2\n",
            "Số sinh viên có tên 'Lan': 0\n",
            "Số sinh viên có họ 'Phan': 0\n"
          ]
        }
      ]
    }
  ]
}