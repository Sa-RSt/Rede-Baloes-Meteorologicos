# Balão meteorológico

O balão meteorológico é responsável pela coleta de dados ambientais e pelo envio das leituras dos sensores ao centro de comando utilizando comunicação LoRa.

## Hardware

- Heltec WiFi LoRa 32 V3;
- DHT11 — sensor de temperatura e umidade;
- BMP280 — sensor de pressão atmosférica e temperatura;
- Antena LoRa;
- Bateria ou fonte de alimentação.

Os modelos dos sensores listados correspondem à configuração prevista para o projeto e ainda devem ser confirmados na implementação definitiva.

## Grandezas monitoradas

| Grandeza | Unidade |
|---|---|
| Temperatura | °C |
| Umidade relativa | % |
| Pressão atmosférica | hPa |
| Altitude estimada | m |
| Tensão da bateria | V |

A altitude pode ser estimada a partir da pressão atmosférica, enquanto a tensão da bateria pode ser obtida por meio de uma entrada analógica com circuito de medição adequado.

## Configuração

### Identificador do balão

Antes de compilar e gravar o código `balao.ino`, configure a constante `ID_BALAO` com o identificador do dispositivo.

Exemplo:

```cpp
constexpr char ID_BALAO[] = "BALAO01";
```

Cada balão deve possuir um identificador único, permitindo que o centro de comando identifique a origem das leituras recebidas.

### Intervalo de transmissão

A constante `INTERVALO_MS` define o intervalo entre as tentativas de transmissão dos dados, em milissegundos.

```cpp
constexpr unsigned long INTERVALO_MS = 20000UL;
```

Por padrão, o intervalo é de 20 segundos.

### Modo de simulação

O firmware permite utilizar dados simulados para testar a comunicação sem a necessidade de sensores físicos.

```cpp
constexpr bool MODO_SIMULACAO = true;
```

- `true`: utiliza dados simulados;
- `false`: utiliza as funções de leitura dos sensores reais.

O modo de leitura real deve ser habilitado somente após a implementação e inicialização dos sensores.

## Comunicação LoRa

Os parâmetros de comunicação devem ser compatíveis com os utilizados pelo centro de comando.

| Parâmetro | Valor |
|---|---|
| Frequência | 915,5 MHz |
| Largura de banda (BW) | 125 kHz |
| Spreading Factor (SF) | 9 |
| Coding Rate (CR) | 4/5 |
| Sync Word | `0x12` |
| Potência de transmissão | 10 dBm |
| CRC | Habilitado |

Caso algum parâmetro de comunicação seja alterado, verifique a configuração correspondente no centro de comando.

## Formato das mensagens

Os dados são transmitidos via LoRa em formato CSV, seguindo a estrutura:

```text
ID,sequencia,temperatura,umidade,pressao,altitude,bateria
```

Exemplo:

```text
BALAO01,0,25.30,65.40,1013.25,100.00,4.10
```

O número de sequência é incrementado após cada transmissão bem-sucedida.

## Compilação e gravação

1. Abra o arquivo `balao.ino` na Arduino IDE.
2. Instale o suporte à placa Heltec WiFi LoRa 32 V3 e as bibliotecas compatíveis com o hardware.
3. Conecte a placa ao computador via USB.
4. Selecione a placa e a porta serial correspondente.
5. Configure o identificador do balão.
6. Verifique o modo de operação e os parâmetros LoRa.
7. Compile e grave o código no dispositivo.

A implementação atual do rádio utiliza uma biblioteca e uma pinagem que precisam ser adaptadas à Heltec WiFi LoRa 32 V3 antes da gravação.

## Verificação do funcionamento

Abra o monitor serial da Arduino IDE com velocidade de 115200 baud para acompanhar:

- Inicialização do módulo LoRa;
- Modo de operação selecionado;
- Pacotes transmitidos;
- Eventuais erros de leitura ou transmissão.

Para validar a comunicação completa, utilize um centro de comando com a recepção LoRa implementada e configurada com os mesmos parâmetros.

**Importante:** conecte a antena LoRa à placa antes de iniciar as transmissões.