# AUTOMATIZAR-POR-COMANDO-DE-VOZ

Um **assistente virtual por comando de voz** desenvolvido em Python que permite automatizar tarefas simples no seu PC, como abrir sites, contar piadas, pesquisar no Wikipedia e etc.

Este projeto utiliza **microfone em tempo real** para capturar comandos de voz e responde usando voz sintetizada via `gTTS`.

---

# Funcionalidades

- Captura áudio do microfone em tempo real usando `speech_recognition`.
- Executa comandos como:
  - Abrir **YouTube** e **Google** no navegador.
  - Contar piadas com `pyjokes`.
  - Pesquisar resumos no **Wikipedia**.
  - Encerrar o programa com o comando `"exit please"`.
- Responde com voz sintetizada usando `gTTS` + `pygame`.
- Evita erros de arquivo bloqueado criando arquivos de áudio temporários únicos.

---

# Bibliotecas e Tecnologias

- Python 3.10
- [SpeechRecognition](https://pypi.org/project/SpeechRecognition/)
- [PyAudio](https://pypi.org/project/PyAudio/)
- [gTTS](https://pypi.org/project/gTTS/)
- [pygame](https://pypi.org/project/pygame/)
- [pyjokes](https://pypi.org/project/pyjokes/)
- [wikipedia](https://pypi.org/project/wikipedia/)

---

# Requisitos

- Microfone funcionando no computador.
- Windows, Linux ou macOS.
- Python 3.10 recomendado (para compatibilidade com PyAudio).

---


