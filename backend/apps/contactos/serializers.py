from __future__ import annotations

from typing import Any

from rest_framework import serializers

from apps.nucleo.enums import TipoPedido


class PedidoContactoSerializer(serializers.Serializer[Any]):
    nome = serializers.CharField(
        min_length=2,
        max_length=150,
        error_messages={
            "required": "Indique o seu nome.",
            "blank": "Indique o seu nome.",
            "min_length": "O nome tem de ter pelo menos 2 caracteres.",
            "max_length": "O nome não pode ter mais de 150 caracteres.",
        },
    )
    email = serializers.EmailField(
        max_length=254,
        error_messages={
            "required": "Indique o seu e-mail.",
            "blank": "Indique o seu e-mail.",
            "invalid": "Indique um e-mail válido.",
        },
    )
    organizacao = serializers.CharField(
        max_length=150,
        required=False,
        allow_blank=True,
        default="",
        error_messages={"max_length": "A organização não pode ter mais de 150 caracteres."},
    )
    tipo = serializers.ChoiceField(
        choices=TipoPedido.choices,
        error_messages={
            "invalid_choice": "Escolha um tipo de pedido válido.",
            "required": "Escolha o tipo de pedido.",
        },
    )
    mensagem = serializers.CharField(
        min_length=20,
        max_length=5000,
        error_messages={
            "required": "Descreva o problema.",
            "blank": "Descreva o problema.",
            "min_length": "A mensagem tem de ter pelo menos 20 caracteres.",
            "max_length": "A mensagem não pode ter mais de 5000 caracteres.",
        },
    )
    consentimento = serializers.BooleanField(
        error_messages={"required": "É necessário aceitar o tratamento dos dados."}
    )
    website = serializers.CharField(required=False, allow_blank=True, default="", max_length=200)
    turnstile_token = serializers.CharField(
        required=False, allow_blank=True, default="", max_length=4096
    )

    def validate_consentimento(self, valor: bool) -> bool:
        if not valor:
            raise serializers.ValidationError("É necessário aceitar o tratamento dos dados.")
        return valor


class RespostaOkSerializer(serializers.Serializer[Any]):
    ok = serializers.BooleanField()


class TipoPedidoSerializer(serializers.Serializer[Any]):
    valor = serializers.CharField()
    rotulo = serializers.CharField()
    icone = serializers.CharField()
