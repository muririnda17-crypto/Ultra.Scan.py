#!/usr/bin/env python3

# ==========================================================
#                 SCANNER.MURILOSS ULTRA
#              PRECISION DIAGNOSTIC SYSTEM
#
#                  TERMUX ANDROID EDITION
#
#                    PARTE 1/2
# ==========================================================


import os
import sys
import json
import time
import platform
import subprocess

from datetime import datetime



# ==========================================================
# CONFIGURAÇÃO PRINCIPAL
# ==========================================================


SCANNER = "SCANNER.MURILOSS ULTRA"

VERSION = "5.0 PRECISION"



REPORT = {

    "scanner": SCANNER,

    "version": VERSION,

    "inicio": str(datetime.now()),

    "permissoes": {},

    "analises": {},

    "resumo": {}

}



# ==========================================================
# CORES
# ==========================================================


RESET = "\033[0m"

GREEN = "\033[92m"

RED = "\033[91m"

YELLOW = "\033[93m"

CYAN = "\033[96m"

BLUE = "\033[94m"

WHITE = "\033[97m"



# ==========================================================
# INTERFACE
# ==========================================================


def limpar():

    os.system("clear")



def linha():

    print(

        BLUE +

        "=" * 75 +

        RESET

    )



def titulo(texto):

    linha()

    print(

        CYAN +

        texto.center(75)

        +

        RESET

    )

    linha()



def progresso(texto):


    print()

    print(

        CYAN +

        texto +

        RESET

    )


    total = 40


    for i in range(total + 1):


        barra = (

            "█" * i

            +

            "-" * (total-i)

        )


        porcentagem = int(

            i * 100 / total

        )


        print(

            f"\r[{barra}] {porcentagem}%",

            end=""

        )


        time.sleep(0.03)


    print()



# ==========================================================
# EXECUTOR DE COMANDOS
# ==========================================================


def executar(comando):


    try:


        resultado = subprocess.check_output(

            comando,

            shell=True,

            stderr=subprocess.DEVNULL,

            text=True

        )


        if resultado.strip():

            return resultado.strip()



        return "NÃO DISPONÍVEL"



    except:


        return "NÃO DISPONÍVEL"



# ==========================================================
# STATUS DO RELATÓRIO
# ==========================================================


def status_detectado():

    return "✓ DETECTADO"



def status_nao_detectado():

    return "✗ NÃO DETECTADO"



def status_limitado():

    return "⚠ NÃO CONFIRMADO"



# ==========================================================
# SISTEMA DE AUTORIZAÇÃO
# ==========================================================


def pedir_permissao():


    titulo(

        "AUTORIZAÇÃO DO USUÁRIO"

    )


    print("""

O SCANNER.MURILOSS irá analisar apenas
informações disponíveis no próprio aparelho.

Análises:

[1] Informações do sistema
[2] Hardware
[3] Rede
[4] VPN e Proxy
[5] Aplicativos
[6] Arquivos acessíveis


Digite SIM para iniciar.
Digite NÃO para cancelar.

""")


    resposta = input(

        "Autorizar análise: "

    )



    permitido = (

        resposta.lower()

        ==

        "sim"

    )



    REPORT["permissoes"] = {


        "usuario":

        "AUTORIZADO"

        if permitido

        else

        "NEGADO",



        "horario":

        str(datetime.now())

    }



    return permitido



# ==========================================================
# SALVAR INFORMAÇÕES
# ==========================================================


def salvar(nome, dados):


    REPORT["analises"][nome] = dados



# ==========================================================
# TELA INICIAL
# ==========================================================


def inicio():


    limpar()


    titulo(

        SCANNER

    )


    print(

        WHITE +

        """

        ULTRA MOBILE DIAGNOSTIC SYSTEM

              PRECISION REPORT

        """

        +

        RESET

    )


    print(

        "Versão:",

        VERSION

    )


    print(

        "Data:",

        datetime.now()

    )


    linha()



# ==========================================================
# ANÁLISE DO SISTEMA
# ==========================================================


def analisar_sistema():


    progresso(

        "Coletando informações do sistema Android..."

    )


    dados = {


        "Fabricante":

        executar(

            "getprop ro.product.manufacturer"

        ),



        "Modelo":

        executar(

            "getprop ro.product.model"

        ),



        "Versão Android":

        executar(

            "getprop ro.build.version.release"

        ),



        "API":

        executar(

            "getprop ro.build.version.sdk"

        ),



        "Arquitetura":

        platform.machine(),



        "Kernel":

        executar(

            "uname -a"

        )

    }



    salvar(

        "Sistema",

        dados

    )



    print(

        GREEN +

        "✓ Sistema analisado"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE HARDWARE
# ==========================================================


def analisar_hardware():


    progresso(

        "Analisando hardware..."

    )


    dados = {


        "CPU":

        executar(

            "cat /proc/cpuinfo | head -40"

        ),



        "Memória":

        executar(

            "cat /proc/meminfo | head -30"

        ),



        "Tempo ligado":

        executar(

            "uptime"

        )

    }



    salvar(

        "Hardware",

        dados

    )


    print(

        GREEN +

        "✓ Hardware analisado"

        +

        RESET

    )



# ==========================================================
# CONTINUA NA PARTE 2/2
# ==========================================================
# ==========================================================
#                 SCANNER.MURILOSS ULTRA
#              PRECISION DIAGNOSTIC SYSTEM
#
#                    PARTE 2/2
# ==========================================================



# ==========================================================
# ANÁLISE DE ARMAZENAMENTO
# ==========================================================


def analisar_armazenamento():


    progresso(

        "Analisando armazenamento..."

    )


    dados = {


        "Uso do armazenamento":

        executar(

            "df -h"

        ),



        "Arquivos públicos":

        executar(

            "ls -la ~/storage/shared 2>/dev/null"

        ),



        "Diretório atual":

        executar(

            "pwd"

        )

    }



    salvar(

        "Armazenamento",

        dados

    )


    print(

        GREEN +

        "✓ Armazenamento analisado"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE REDE
# ==========================================================


def analisar_rede():


    progresso(

        "Analisando rede e conectividade..."

    )


    dados = {


        "Interfaces":

        executar(

            "ip addr"

        ),



        "Rotas":

        executar(

            "ip route"

        ),



        "DNS":

        executar(

            "getprop | grep dns"

        ),



        "Conectividade":

        executar(

            "ping -c 1 8.8.8.8"

        )

    }



    salvar(

        "Rede",

        dados

    )


    print(

        GREEN +

        "✓ Rede analisada"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE VPN E PROXY COM PRECISÃO
# ==========================================================


def analisar_vpn_proxy():


    progresso(

        "Executando diagnóstico VPN e Proxy..."

    )


    interfaces = executar(

        "ip addr"

    )


    rotas = executar(

        "ip route"

    )


    proxy = executar(

        "getprop | grep proxy"

    )



    evidencias_vpn = []



    if "tun" in interfaces.lower():

        evidencias_vpn.append(

            "Interface TUN encontrada"

        )


    if "ppp" in interfaces.lower():

        evidencias_vpn.append(

            "Interface PPP encontrada"

        )


    if "vpn" in interfaces.lower():

        evidencias_vpn.append(

            "Referência VPN encontrada"

        )



    if evidencias_vpn:


        vpn_status = status_detectado()


    else:


        vpn_status = status_limitado()



    if (

        proxy != "NÃO DISPONÍVEL"

        and

        proxy.strip()

    ):


        proxy_status = status_detectado()


    else:


        proxy_status = status_nao_detectado()



    dados = {


        "VPN": {


            "Status":

            vpn_status,


            "Evidências":

            evidencias_vpn,


            "Interfaces analisadas":

            interfaces,


            "Rotas analisadas":

            rotas

        },



        "Proxy": {


            "Status":

            proxy_status,


            "Dados encontrados":

            proxy

        },



        "Explicação":

        "O resultado é baseado somente nas informações que o Android disponibiliza ao scanner."

    }



    salvar(

        "VPN e Proxy",

        dados

    )


    print(

        GREEN +

        "✓ VPN/Proxy analisados"

        +

        RESET

    )



# ==========================================================
# ANÁLISE DE APLICATIVOS
# ==========================================================


def analisar_aplicativos():


    progresso(

        "Analisando aplicativos disponíveis..."

    )


    pacotes = executar(

        "pm list packages"

    )



    dados = {


        "Lista de pacotes":

        pacotes,



        "Observação":

        "O scanner não acusa aplicativo como ameaça sem evidência. Apenas coleta informações disponíveis."

    }



    salvar(

        "Aplicativos",

        dados

    )


    print(

        GREEN +

        "✓ Aplicativos analisados"

        +

        RESET

    )



# ==========================================================
# RELATÓRIO COMPLETO
# ==========================================================


def gerar_relatorio():


    linha()


    print(

        CYAN +

        "RELATÓRIO COMPLETO SCANNER.MURILOSS"

        +

        RESET

    )


    linha()



    print(

        "Scanner:",

        REPORT["scanner"]

    )


    print(

        "Versão:",

        REPORT["version"]

    )


    print()



    print(

        WHITE +

        "PERMISSÃO"

        +

        RESET

    )


    print(

        REPORT["permissoes"]

    )


    linha()



    for modulo, dados in REPORT["analises"].items():


        print()


        print(

            CYAN +

            ">>>",

            modulo,

            RESET

        )


        print(

            "-" * 70

        )


        if isinstance(dados, dict):


            for item, valor in dados.items():


                print(

                    "\n",

                    item,

                    ":"

                )


                print(valor)



        else:


            print(dados)



        print(

            "-" * 70

        )



    linha()


    print(

        GREEN +

        "✓ DIAGNÓSTICO FINALIZADO"

        +

        RESET

    )


    linha()



# ==========================================================
# EXECUÇÃO PRINCIPAL
# ==========================================================


def main():


    inicio()



    autorizado = pedir_permissao()



    if autorizado:


        analisar_sistema()


        analisar_hardware()


        analisar_armazenamento()


        analisar_rede()


        analisar_vpn_proxy()


        analisar_aplicativos()


        gerar_relatorio()



    else:


        print(

            YELLOW +

            "Análise cancelada pelo usuário."

            +

            RESET

        )



# ==========================================================
# INICIAR SCANNER
# ==========================================================


if __name__ == "__main__":


    main()



# ==========================================================
#                 FIM SCANNER.MURILOSS ULTRA
# ==========================================================