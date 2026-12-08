# Modular Glass — mostrador para Galaxy Watch (Wear OS)

Mostrador digital no estilo "modular": horário grande no canto superior direito, dia e data à esquerda, uma complicação larga no meio e uma grade de complicações embaixo, sobre fundo preto com cor de destaque. Design original, sem nenhum recurso da Apple.

Feito em **Watch Face Format (WFF) v2**: é um APK só de recursos, sem código. Funciona em relógios com **Wear OS 5 ou mais novo** (Galaxy Watch 7, Ultra, 8 e outros que receberam o Wear OS 5/6).

| Normal | Always On (AOD) | Verde + Arredondada | Ciano + Mono |
|---|---|---|---|
| ![](docs/01_interativo_laranja_moderna.png) | ![](docs/02_ambiente_aod.png) | ![](docs/03_variante_verde_arredondada.png) | ![](docs/04_variante_ciano_mono.png) |

## Recursos

- **Complicação central grande** (texto longo, texto curto ou barra de progresso). Padrão: próximo evento da agenda. Dá para trocar por clima, agenda, etc.
- **3 complicações pequenas** (texto curto, anel de progresso, imagem ou ícone). Padrão: bateria, passos e nascer/pôr do sol.
- **2 atalhos personalizáveis** (círculos ao lado dos batimentos): escolha "Atalho do app" e o app que quiser abrir com um toque.
- **Batimentos cardíacos** nativos com ícone de coração. Tocar abre a medição de batimentos (Samsung Health no Galaxy Watch).
- **4 fontes para o horário**: Moderna (Inter), Condensada (Roboto Condensed), Arredondada (Nunito) e Mono (JetBrains Mono).
- **9 cores de destaque**: Laranja, Ciano, Verde, Rosa, Roxo, Amarelo, Vermelho, Azul e Branco.
- **12/24 h** segue a configuração do relógio.
- **Modo Always On** simplificado: só horário, data e a complicação central, com quase todo o resto apagado para gastar menos bateria.

## Download

Baixe o `ModularGlass-1.0.0.apk` na página de [Releases](../../releases/latest).

## Como instalar no Galaxy Watch

### 1. Ative a depuração no relógio
1. No relógio: **Configurações > Sobre o relógio > Informações do software**.
2. Toque **7 vezes** em **Versão do software** até aparecer "Modo de desenvolvedor ativado".
3. Volte para **Configurações > Opções do desenvolvedor** e ative **Depuração ADB** e **Depuração por Wi-Fi** (Depuração sem fio).
4. Deixe o relógio e o celular **na mesma rede Wi-Fi**. Em **Depuração por Wi-Fi**, anote o **IP:porta** e, se pedir, toque em **Parear novo dispositivo** para ver o código de pareamento.

### 2a. Instalar pelo celular (sem PC)
Use um app gratuito da Play Store:

- **Bugjaeger**: toque no ícone de conexão, escolha "Pair device with pairing code" (ou conectar por Wi-Fi), digite o IP:porta e o código do relógio. Depois vá na aba de pacotes, toque em **instalar (+)** e escolha o `ModularGlass-1.0.0.apk`.
- **Wear Installer 2**: digite o IP do relógio, pareie com o código, escolha o APK e toque em **Instalar**.

### 2b. Instalar pelo PC (adb)
```
adb pair IP:PORTA_DE_PAREAMENTO      # digite o código mostrado no relógio
adb connect IP:PORTA
adb install ModularGlass-1.0.0.apk
```

### 3. Escolher o mostrador
1. No relógio, **toque e segure** o mostrador atual.
2. Gire até o fim da lista e toque em **+ Adicionar mostrador**. Escolha **Modular Glass**.
3. Toque em **Personalizar** (ícone de lápis) para trocar **cor**, **fonte** e as **complicações/atalhos**. Use o aro (ou deslize na tela) para mudar a opção e deslize para o lado para passar de página.

> Também dá para personalizar pelo app **Galaxy Wearable** no celular, em Mostradores.

## Observações

- Os **atalhos** aparecem como `+` até você escolher um app em **Personalizar > Complicações > Atalho do app**.
- O **batimento** mostra `--` até o relógio fazer a primeira leitura (o sensor precisa estar em contato com o pulso).
- Para **clima** no meio, escolha a complicação de clima do Samsung em **Personalizar > Complicações**.
- Desinstalar: Configurações > Aplicativos > Modular Glass > Desinstalar.

## Compilar

Requer JDK 17 e Android SDK.

```
./build.sh   # gera o XML, valida com o WFF validator, compila, assina e roda o teste de memória
```

O `tools/gen_watchface.py` gera o `app/src/main/res/raw/watchface.xml`. A assinatura lê `~/watchface-signing/signing.properties`, que fica fora do repositório.

## Licenças

Fontes incluídas (subconjunto só com os dígitos): Inter, Roboto Condensed, Nunito e JetBrains Mono, todas sob a **SIL Open Font License 1.1**. Veja a pasta `licenses/`. O código do projeto está sob a licença MIT.
