# BLACK for PS Vita

*Português mais abaixo.*

A native PS Vita port of **BLACK** (Criterion / Electronic Arts, 2006), made from the original Xbox version of the game
by static recompilation: the game's own code runs as ARM code on the Vita, drawing with the Vita's GPU. It is not an
emulator. **No game files are included: you need your own copy of the game.**

Port by HenryKun55, made with love. Not affiliated with or endorsed by Electronic Arts, Criterion or Sony.

## What you need

- A PS Vita or PS TV with HENkaku / h-encore (firmware 3.60 to 3.74) and VitaShell.
- "Enable Unsafe Homebrew" on, in Settings > HENkaku Settings.
- `libshacccg.suprx` in `ur0:data/` (the usual shader compiler file; the ShaRKBR33D app installs it).
- The files of **your own** copy of BLACK for the original Xbox, about 2 GB free on the memory card.

## Installing

1. Install `black.vpk` with VitaShell.
2. Extract your disc image on a PC. You need `default.xbe`, `GlobData.bin` and the folders `chars`, `data`, `export`,
   `language`, `levels`, `sound` and `videos`.
3. `default.xbe` must be the one of the **USA** release.
4. Copy everything to `ux0:data/black/game/` (so that `ux0:data/black/game/default.xbe` exists).
5. Start BLACK. The first minutes make the shaders and stutter; they are kept for the next time.

## Controls (default)

| Vita | Does |
|---|---|
| Left / right stick | move / look |
| R | fire |
| L (tap) | aim; tap again to stop |
| Triangle | throw a grenade |
| Cross / circle / square | reload / melee / interact |
| L + triangle | suppressor on / off |
| L + square | crouch |
| D-pad left / right | previous / next weapon |
| D-pad up / down | fire mode, scope zoom / health pack |
| L + d-pad down | next music track |
| Start / select | pause / objectives |

Every button can be changed in **Options > Controller**, which also has the layouts (L held to aim, classic), the
sensitivities, the touch areas and the gyro. Touch and gyro are **off** by default.

## Updates

At start the game asks GitHub whether there is a newer version (3 seconds at most; without Wi-Fi it just starts). When
there is one you choose: cross installs it, circle skips it. Saves, settings and game files are kept. Turn the check
off, or check by hand, in **Options > Recomp Settings > About**. If an update fails, the reason is in
`ux0:data/black/update/update.log`; installing the new `black.vpk` with VitaShell always works.

## Credits

- **TGP482**: [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) and the
  [BLACK port for PC](https://github.com/TGP482/BLACK-XBERecomp) this one is built on. Without that work there would be
  no Vita port.
- **HenryKun55**: the PS Vita port.
- VitaSDK, vitaShaRK and the Vita homebrew community; curl, OpenSSL, zlib, libpng, toml++; the Oswald font (OFL).
- BLACK is (c) Electronic Arts Inc.

## Licences

- The XBE Recomp SDK is MIT, Copyright (c) 2026 TGP482: its text is in the .vpk as `licenses/XBE-Recomp-LICENSE.txt`.
- The BLACK PC port this is built on **has no licence file**. This port adds none to
  it and claims none over it: its code stays TGP482's, under whatever terms its author gives it.
- The libraries' licences are in `licenses/THIRD_PARTY.txt`.
- No game file (levels, sound, video, the `default.xbe`) is in this repository or in the .vpk. The program in the .vpk is
  made by translating the code of the game's `default.xbe`. The LiveArea pictures come from the cover of the game: EA's
  art and lettering.
- This repository holds releases only.

---

# BLACK para PS Vita

Port nativo para PS Vita de **BLACK** (Criterion / Electronic Arts, 2006), feito a partir da versão do Xbox original
por recompilação estática: o código do próprio jogo roda como código ARM no Vita e desenha com a GPU do Vita. Não é um
emulador. **Nenhum arquivo do jogo vem junto: você precisa da sua própria cópia.**

Port por HenryKun55, feito com amor. Sem vínculo com a Electronic Arts, a Criterion ou a Sony.

## O que você precisa

- Um PS Vita ou PS TV com HENkaku / h-encore (firmware 3.60 a 3.74) e o VitaShell.
- "Enable Unsafe Homebrew" ligado, em Configurações > HENkaku Settings.
- `libshacccg.suprx` em `ur0:data/` (o arquivo de shaders de sempre; o app ShaRKBR33D instala).
- Os arquivos da **sua** cópia de BLACK para o Xbox original, com uns 2 GB livres no cartão.

## Instalação

1. Instale o `black.vpk` pelo VitaShell.
2. Extraia a imagem do seu disco em um PC. Você precisa do `default.xbe`, do `GlobData.bin` e das pastas `chars`,
   `data`, `export`, `language`, `levels`, `sound` e `videos`.
3. O `default.xbe` tem que ser o da versão **americana**.
4. Copie tudo para `ux0:data/black/game/` (tem que existir `ux0:data/black/game/default.xbe`).
5. Abra o BLACK. Os primeiros minutos criam os shaders e dão umas travadas; eles ficam guardados para a próxima vez.

## Controles (padrão)

| Vita | Faz |
|---|---|
| Analógico esquerdo / direito | andar / olhar |
| R | atirar |
| L (um toque) | mirar; outro toque para de mirar |
| Triângulo | jogar granada |
| X / bolinha / quadrado | recarregar / coronhada / interagir |
| L + triângulo | põe e tira o silenciador |
| L + quadrado | agachar |
| Direcional esquerda / direita | arma anterior / próxima |
| Direcional cima / baixo | modo de tiro e zoom / kit médico |
| L + direcional baixo | próxima música |
| Start / select | pausa / objetivos |

Todos os botões podem ser trocados em **Options > Controller**, que também tem os layouts (segurar L para mirar,
clássico), as sensibilidades, as áreas de toque e o giroscópio. Toque e giroscópio vêm **desligados**.

## Atualizações

Ao abrir, o jogo pergunta ao GitHub se há uma versão nova (no máximo 3 segundos; sem Wi-Fi ele só abre). Se houver, você
escolhe: X instala, bolinha pula. Saves, configurações e arquivos do jogo são mantidos. Para desligar a checagem, ou
checar na hora: **Options > Recomp Settings > About**. Se uma atualização falhar, o motivo está em
`ux0:data/black/update/update.log`; instalar o `black.vpk` novo pelo VitaShell sempre funciona.

## Créditos

- **TGP482**: [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) e o
  [port de BLACK para PC](https://github.com/TGP482/BLACK-XBERecomp) em que este se baseia. Sem esse trabalho não
  existiria o port para Vita.
- **HenryKun55**: o port para PS Vita.
- VitaSDK, vitaShaRK e a comunidade homebrew do Vita; curl, OpenSSL, zlib, libpng, toml++; a fonte Oswald (OFL).
- BLACK é (c) Electronic Arts Inc.

## Licenças

- O SDK do XBE Recomp é MIT, Copyright (c) 2026 TGP482: o texto vai no .vpk como `licenses/XBE-Recomp-LICENSE.txt`.
- O port de BLACK para PC em que este se baseia **não tem arquivo de licença**. Este port
  não acrescenta nenhuma licença a ele: o código continua sendo do TGP482, nos termos que o autor der.
- As licenças das bibliotecas estão em `licenses/THIRD_PARTY.txt`.
- Nenhum arquivo do jogo (fases, sons, vídeos, o `default.xbe`) está neste repositório nem no .vpk. O programa do .vpk é
  feito traduzindo o código do `default.xbe` do jogo. As imagens da LiveArea vêm da capa do jogo: arte e letras da EA.
- Este repositório tem só as releases.
