# Centro de comando

O centro de comando é responsável por receber os dados enviados pelos balões meteorológicos via LoRa e encaminhá-los ao serviço de nuvem por meio do protocolo MQTT, utilizando uma conexão Wi-Fi.

## Hardware

- Heltec WiFi LoRa 32 V3;
- Antena LoRa;
- Fonte de alimentação.

## Configuração

Antes de compilar e gravar o código `centro-comando.ino`, é necessário configurar as informações de conexão Wi-Fi e do broker MQTT.

### Rede Wi-Fi

Localize no código as configurações de conexão Wi-Fi e informe:

- SSID: nome da rede Wi-Fi;
- Senha: senha da rede Wi-Fi.

A rede deve operar na frequência de 2,4 GHz e permitir que o centro de comando acesse o broker MQTT.

### Broker MQTT

Localize no código as configurações MQTT e informe:

| Parâmetro | Descrição |
|---|---|
| Endereço | Endereço IP ou domínio do servidor MQTT |
| Porta | 1883, conforme a configuração do broker do projeto |
| Tópico | `sensores` |

Caso o broker MQTT esteja sendo executado localmente em um computador, utilize o endereço IP desse computador na rede, e não `localhost` ou `127.0.0.1`.

O broker deve estar em execução e acessível pelo centro de comando.

As instruções para executar o serviço receptor MQTT estão disponíveis em [receptor MQTT](../nuvem/receptor-mqtt/README.md).

Não publique credenciais reais da rede Wi-Fi no repositório.

## Comunicação LoRa

O centro de comando deve utilizar os mesmos parâmetros de comunicação configurados nos balões meteorológicos.

| Parâmetro | Valor |
|---|---|
| Frequência | 915,5 MHz |
| Largura de banda (BW) | 125 kHz |
| Spreading Factor (SF) | 12 |
| Coding Rate (CR) | 4/5 |
| Comprimento do preâmbulo | 8 |
| CRC | Habilitado |

## Comunicação com a nuvem

As leituras recebidas dos balões são encaminhadas ao broker MQTT no tópico `sensores`, utilizando mensagens no formato JSON, conforme o modelo de mensagens do projeto.

O identificador de cada balão permite associar as leituras recebidas ao dispositivo de origem.

## Compilação e gravação

1. Abra o arquivo `centro-comando.ino` na Arduino IDE.
2. Instale o suporte à placa Heltec WiFi LoRa 32 V3 e as bibliotecas utilizadas pelo código.
3. Conecte a placa ao computador via USB.
4. Selecione a placa e a porta serial correspondente.
5. Configure o nome e a senha da rede Wi-Fi.
6. Configure o endereço do broker MQTT.
7. Compile e grave o código no dispositivo.

## Verificação do funcionamento

Após a gravação, verifique:

- Se o dispositivo estabeleceu conexão com a rede Wi-Fi;
- Se a conexão com o broker MQTT foi estabelecida;
- Se os pacotes LoRa enviados pelos balões estão sendo recebidos;
- Se as mensagens estão sendo publicadas no tópico MQTT `sensores`;
- Se o serviço de nuvem está recebendo os dados.

Para acompanhar as mensagens publicadas no broker MQTT, é possível utilizar o comando:

`mosquitto_sub -h IP_DO_BROKER -p 1883 -t sensores -v`

Substitua `IP_DO_BROKER` pelo endereço do servidor MQTT.