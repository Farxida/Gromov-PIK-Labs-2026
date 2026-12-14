# Парадигмы и конструкции языков программирования

Громов А.Д., группа ИБМ3-34Б, МГТУ им. Н.Э. Баумана, 2026.

| № | Лабораторная работа | Код | Отчёт |
|---|---|---|---|
| 1 | Основные конструкции языка Python | [lab1](lab1) | [PDF](lab1/Отчёт_ЛР1_Громов_ИБМ3-34Б.pdf), [DOCX](lab1/Отчёт_ЛР1_Громов_ИБМ3-34Б.docx) |
| 2 | Объектно-ориентированные возможности языка Python, вариант 11 | [lab2](lab2) | [PDF](lab2/Отчёт_ЛР2_Громов_ИБМ3-34Б.pdf), [DOCX](lab2/Отчёт_ЛР2_Громов_ИБМ3-34Б.docx) |

## Запуск

ЛР1:

```
cd lab1
python3 biquad_proc.py 1 -5 4
g++ -std=c++17 -Wall -o biquad_oop biquad_oop.cpp
./biquad_oop 1 -5 4
```

ЛР2:

```
cd lab2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
python -m unittest
```

Для ЛР2 нужен Python 3.10 или новее: версия tabulate 0.10.0 из requirements.txt на более старом Python
не устанавливается, в этом случае вместо `pip install -r requirements.txt` подходит `pip install tabulate`.
