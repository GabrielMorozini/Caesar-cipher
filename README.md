# Caesar Cipher

A Python terminal program that encrypts and decrypts messages with the Caesar cipher, using a key chosen by the user.

## Features

- Encrypts and decrypts messages
- User-defined key (1 to 25)
- Preserves uppercase, lowercase, numbers, spaces and punctuation
- Removes accents before encrypting

## How it works

Each letter is shifted through the alphabet by the number of positions set by the key. After `z`, the count wraps back to `a`.

Examples with key 7:

| Original message       | Encrypted              | Decrypted              |
|------------------------|------------------------|------------------------|
| `Olá Mundo!`           | `Vsh Tbukv!`           | `Ola Mundo!`           |
| `Python`               | `Wfaovu`               | `Python`               |
| `Lorem ipsum sit amet` | `Svylt pwzbt zpa htla` | `Lorem ipsum sit amet` |

To decrypt, use the same key. Removed accents are not restored.

## Requirements

- Python 3.10 or higher (the project uses `match`)
- No external libraries

## Getting started

```bash
git clone https://github.com/YOUR-USERNAME/Criptografia.git
cd Criptografia
python main.py
```

## Project structure

```
Criptografia/
├── src/
│   ├── decryption.py   # decryption
│   ├── encryption.py   # encryption
│   ├── menu.py         # logo and menu
│   └── utils.py        # letter shifting and accent removal
├── main.py             # entry point
└── README.md
```

## Disclaimer

This is a study project. The Caesar cipher is easy to break and should not be used to protect real data.

## Author

[Gabriel Morozini](https://github.com/GabrielMorozini)