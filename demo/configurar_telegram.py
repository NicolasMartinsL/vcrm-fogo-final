"""Confere o token do bot, envia uma mensagem de teste e grava o .env.

O token é digitado por você no terminal e fica salvo apenas no arquivo .env.
"""
from __future__ import annotations

import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ENV = Path(__file__).resolve().parents[1] / "vcrm-final-main" / "Codigo" / ".env"


def call(token: str, method: str, **params: str) -> dict:
    """Chama a API do Telegram sem expor o token em mensagens de erro."""
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = urllib.parse.urlencode(params).encode() if params else None
    try:
        with urllib.request.urlopen(url, data=data, timeout=20) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        return json.load(exc)
    except urllib.error.URLError as exc:
        raise SystemExit(f"Sem conexão com o Telegram: {exc.reason}")


def set_value(text: str, key: str, value: str) -> str:
    line = f"{key}={value}"
    if re.search(rf"(?m)^{key}=.*$", text):
        return re.sub(rf"(?m)^{key}=.*$", lambda _: line, text)
    return text.rstrip("\n") + "\n" + line + "\n"


def main() -> None:
    token = input("Cole o token do bot e aperte Enter: ").strip()
    if not re.fullmatch(r"\d+:[\w-]{30,}", token):
        raise SystemExit("Formato inválido. O esperado é 123456789:AA...")

    me = call(token, "getMe")
    if not me.get("ok"):
        raise SystemExit(f"Token recusado: {me.get('description')}")
    print(f"Token válido. Bot: @{me['result']['username']}")

    chat_id = input("Cole o chat ID e aperte Enter: ").strip()
    if not re.fullmatch(r"-?\d+", chat_id):
        raise SystemExit("O chat ID deve conter apenas números.")

    sent = call(token, "sendMessage", chat_id=chat_id,
                text="Teste do monitor de fogo e fumaça: conexão funcionando.")
    if not sent.get("ok"):
        raise SystemExit(f"Não foi possível enviar: {sent.get('description')}")
    print("Mensagem de teste enviada. Confira o Telegram.")

    text = ENV.read_text(encoding="utf-8") if ENV.exists() else ""
    text = set_value(text, "TELEGRAM_BOT_TOKEN", token)
    text = set_value(text, "TELEGRAM_CHAT_ID", chat_id)
    ENV.write_text(text, encoding="utf-8")
    print("Token e chat ID gravados no .env.")


if __name__ == "__main__":
    main()
