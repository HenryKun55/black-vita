# BLACK para PS Vita

**BLACK (2006) rodando nativo no PS Vita. Sem emulador.**

🇬🇧 [Read in English](README.md) · ⬇️ [Baixar a versão mais nova](https://github.com/HenryKun55/black-vita/releases/latest)

Feito com amor por **HenryKun55**, com base no [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) de **TGP482**.

> [!IMPORTANT]
> **Nenhum arquivo do jogo vem junto.** Você precisa da sua própria cópia de BLACK do Xbox original (americana ou europeia).

> [!WARNING]
> Esta é uma **versão de teste**. Só as duas primeiras fases foram jogadas em um Vita real, então as outras podem ter
> problemas.

## O que você precisa

| | |
|---|---|
| 🎮 **Console** | PS Vita ou PS TV com HENkaku ou h-encore |
| ⚙️ **Ajuste** | *Enable Unsafe Homebrew* ligado (Configurações > HENkaku Settings) |
| 📦 **Instalador** | VitaShell |
| 🧩 **Arquivo de gráficos** | `libshacccg.suprx` em `ur0:data/` (o app ShaRKBR33D instala) |
| 💿 **Jogo** | Sua cópia de BLACK do Xbox original, americana ou europeia |
| 💾 **Espaço** | Uns 2 GB livres |

## Plugins

O jogo roda na velocidade máxima normal do Vita (444 MHz) sozinho. **Para ficar mais liso, faça overclock para 500 MHz.**

| Plugin | | O que faz |
|---|---|---|
| **[CapUnlocker](https://github.com/GrapheneCt/CapUnlocker/releases/tag/v1.4)** | Recomendado | Deixa o jogo usar o 4º núcleo do Vita |
| **[PSVshellPlus](https://github.com/GrapheneCt/PSVshellPlus)** | Recomendado | Deixa você pôr o processador em 500 MHz durante o jogo. **O overclock é por sua conta e risco** |

Quase todos os nossos testes foram em 500 MHz. Em 444 MHz dá para jogar, mas as cenas pesadas travam um pouco.

Para instalar o CapUnlocker, copie o `CapUnlocker.skprx` para `ur0:tai/`, adicione esta linha abaixo de `*KERNEL` no
`ur0:tai/config.txt` e reinicie o Vita:

```
*KERNEL
ur0:tai/CapUnlocker.skprx
```

## Como instalar

1. **Baixe** o `black.vpk` na [versão mais nova](https://github.com/HenryKun55/black-vita/releases/latest).
2. **Instale** pelo VitaShell.
3. **Extraia a imagem do seu disco** em um PC. Você precisa de:
   - `default.xbe`
   - `GlobData.bin`
   - as pastas `chars`, `data`, `export`, `language`, `levels`, `sound` e `videos`
4. **Só para o disco europeu:** converta o seu `default.xbe`. [Veja como](#disco-europeu).
5. **Copie tudo** para `ux0:data/black/game/` no Vita.
6. **Abra o BLACK** e jogue!

A pasta deve ficar assim:

```
ux0:data/black/game/
├── default.xbe
├── GlobData.bin
├── chars/
├── data/
├── export/
├── language/
├── levels/
├── sound/
└── videos/
```

Nos primeiros minutos o jogo dá umas travadas, porque o Vita está preparando os gráficos. Isso fica salvo para a
próxima vez.

### Disco europeu

O jogo precisa do `default.xbe` americano. Dá para converter o seu em um PC com Python. Os outros arquivos ficam como
estão.

1. Baixe o [`apply_europe_patch.py`](apply_europe_patch.py) e o
   [`europe.patch`](https://raw.githubusercontent.com/TGP482/BLACK-XBERecomp/main/src/common/europe.patch) (do TGP482).
2. Coloque os dois em uma pasta com o seu `default.xbe`, renomeado para `europe.xbe`.
3. Rode: `python3 apply_europe_patch.py europe.patch europe.xbe default.xbe`
4. Use o `default.xbe` novo. O disco europeu também traz os cinco idiomas.

## Controles

| Botão | Ação |
|---|---|
| Analógico esquerdo / direito | Andar / olhar |
| **R** | Atirar |
| **L** (um toque) | Mirar; outro toque para de mirar |
| **△** | Granada |
| **✕** / **○** / **□** | Recarregar / golpe / pegar ou interagir |
| **L + □** | Agachar |
| **L + △** | Silenciador |
| **← / →** | Trocar de arma |
| **↑ / ↓** | Modo de tiro ou zoom / kit médico |
| **L + ↓** | Próxima música |
| **START / SELECT** | Pausa / objetivos |

Não gostou? Troque qualquer botão em **Options > Controller**. O toque e o giroscópio também ficam lá, e vêm desligados.

## Atualizações

O jogo procura uma versão nova ao abrir. **✕ instala, ○ pula.** Seus saves e os arquivos do jogo ficam guardados.

- **Procurar na hora ou desligar:** Options > Recomp Settings > About.
- **Deu errado?** O motivo fica em `ux0:data/black/update/update.log`. Instalar o `black.vpk` novo pelo VitaShell sempre
  funciona.

## Idiomas

O **português do Brasil** já vem junto: menus, dicas, objetivos e mensagens. Inglês, francês, alemão, italiano e espanhol
vêm da sua cópia do jogo. As vozes continuam em inglês.

O jogo segue o idioma do seu Vita. Para escolher outro, vá em **Options > Recomp Settings > General > Language** e abra o
jogo de novo.

## Créditos

- **TGP482**: o [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) e o
  [port de BLACK para PC](https://github.com/TGP482/BLACK-XBERecomp). **Sem esse trabalho, este port não existiria.**
- **HenryKun55**: o port para PS Vita.
- **VitaSDK, vitaShaRK e a comunidade homebrew do Vita**, curl, OpenSSL, zlib, libpng, toml++ e a fonte Oswald.

## Licenças e direitos

- **SDK do XBE Recomp:** MIT, Copyright (c) 2026 TGP482. O texto está dentro do `.vpk`, em `licenses/`.
- **Port de BLACK para PC:** não tem arquivo de licença. O código é do TGP482, e este projeto não acrescenta licença a ele.
- **Outras bibliotecas:** veja `licenses/THIRD_PARTY.txt` dentro do `.vpk`.
- **O jogo:** BLACK é (c) Electronic Arts Inc. O programa do `.vpk` é feito traduzindo o código do jogo, e as imagens do
  menu vêm da capa dele. Fases, sons e vídeos não estão incluídos.

Este projeto não tem vínculo com a Electronic Arts, a Criterion ou a Sony.
