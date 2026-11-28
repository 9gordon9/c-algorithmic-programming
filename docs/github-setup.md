# Розгортання репозиторію GitHub

[← Програма](../README.md)

## Викладач: створення

1. Створи на GitHub порожній **Private** repository, наприклад `c-algorithmic-programming`. Не додавай README, license або .gitignore через вебінтерфейс, якщо імпортуєш готову папку.
2. Розпакуй ZIP і відкрий термінал у каталозі `c-learning`.
3. Виконай команди нижче, замінивши `OWNER` на фактичного власника. Налаштуй Git identity та автентифікацію GitHub за потреби; не зберігай токени у файлах репозиторію.

```bash
git init -b main
git add .
git commit -m "init: C curriculum and week 01"
git remote add origin https://github.com/OWNER/c-algorithmic-programming.git
git push -u origin main
```

4. Settings → Collaborators: запроси студента; якщо це репозиторій студента, студент запрошує викладача. Не надавай доступ іншим студентам.
5. У Settings → Actions перевір дозволи workflow, залиш мінімальні read-only permissions і не додавай secrets. Перевір перший запуск CI в Actions; за потреби перенеси введення CI до Phase 2 згідно з P8. GitHub-hosted CI не є доказом виконання всіх задач: він перевіряє лише `ready`.

## Студент: початок роботи

Після прийняття запрошення:

```bash
git clone https://github.com/OWNER/c-algorithmic-programming.git
cd c-algorithmic-programming
```

Далі відкрий `README.md` і [тиждень 01](../tasks/week-01/README.md). Виконуй `git pull` перед початком нової роботи. Якщо викладач та студент змінюють однаковий файл, узгоджуйте зміни перед push.

## Важливо

Master-документ P8 з конфіденційним Assessment Bank, приховані тести та викладацькі записи не завантажувати до студентського репозиторію. Не запускати неперевірений студентський код на особистому комп’ютері викладача. Локальний тестувальник не є security sandbox. Повна довідка — [P7](p7-reference.md).
