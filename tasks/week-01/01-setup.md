# 01 — Налаштування середовища

[← Тиждень 01](README.md) · [Далі: теорія →](02-theory.md)

## Мінімальний набір

- GCC або Clang, Git, Python 3 (тільки запуск готового тестувальника), редактор VS Code.
- Встанови [VS Code](https://code.visualstudio.com/) та за потреби розширення Microsoft C/C++. Назва розширення не означає, що ми використовуємо C++.
- Вибери **один** варіант для своєї ОС. Команди Bash надалі запускай з кореня репозиторію.

### Windows — WSL2 (рекомендовано)

У PowerShell з правами адміністратора, якщо WSL ще не встановлено:

```powershell
wsl --install
```

Після перезапуску, якщо потрібен, відкрий Ubuntu та виконай:

```bash
sudo apt update
sudo apt install build-essential clang git python3
```

У VS Code використовуй розширення WSL та відкривай репозиторій із середовища Ubuntu. Не змішуй Windows PowerShell і Bash-команди в одній інструкції. [Документація WSL](https://learn.microsoft.com/windows/wsl/install).

### Windows — MSYS2 (альтернатива)

Встанови [MSYS2](https://www.msys2.org/), відкрий **UCRT64**, встанови інструменти:

```bash
pacman -S --needed mingw-w64-ucrt-x86_64-gcc git python
```

Використовуй UCRT64 для команд нижче; якщо `python3` недоступний, заміни його на `python`. Sanitizers можуть бути недоступні — перевірку виконаємо у Linux CI.

### Linux (Ubuntu / Debian)

```bash
sudo apt update
sudo apt install build-essential clang git python3
```

### macOS

```bash
xcode-select --install
```

Якщо Command Line Tools уже встановлені, повторно встановлювати їх не потрібно. Перевір `clang`, `git`, `python3`; за потреби встанови Python з [python.org](https://www.python.org/downloads/). Використовуй `clang` замість `gcc`.

## Перевірка

```bash
cc --version
git --version
python3 --version
```

У MSYS2 за потреби `gcc --version` замість `cc --version`. У каталозі репозиторію:

```bash
python3 scripts/learn.py validate
python3 scripts/learn.py smoke --cc gcc
python3 scripts/learn.py list --week 1
```

На macOS для smoke використовуй `--cc clang`. Очікуємо `PASS` для каталогу 382 задач і обох демонстраційних тестів. Це лише перевірка середовища, а не виконання задач тижня.

## Перша компіляція

У корені репозиторію створи `tasks/week-01/practice/main.c` з прикладом із [теорії](02-theory.md). У Bash:

```bash
mkdir -p .build
gcc -std=c99 -Wall -Wextra -Wpedantic -O2 tasks/week-01/practice/main.c -o .build/main
./.build/main
```

На macOS заміни `gcc` на `clang`; у MSYS2 можеш додати `.exe` до імені вихідного файла. `.build/` ігнорується Git.

Якщо компілятор повідомляє помилку, прочитай першу діагностику, номер рядка і причину. Виправ код та повтори компіляцію. Не додавай виконувані файли до Git.

## Git

Якщо репозиторій уже створив викладач, клонувати його потрібно лише один раз (отримай URL приватного репозиторію). Після виконання вправи використовуй `git status`, `git add`, `git commit`, `git push`. На першому тижні окрема гілка не обов’язкова. [Налаштування GitHub](../../docs/github-setup.md).
