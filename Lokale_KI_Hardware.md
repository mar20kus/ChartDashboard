# Lokale KI-Modelle: Hardware, Software und Freigabe

Stand: Oktober 2026

## Ausgangslage

| Kriterium | Antwort |
|---|---|
| Budget | 4.000 bis 6.000 € |
| Modellgröße | Noch offen, soll möglichst flexibel bleiben |
| Ökosystem | NVIDIA (CUDA) |
| Nutzer | Ich selbst, gelegentlich ein externer Bekannter |
| Betriebssystem | Linux bevorzugt |
| Betrieb | 24/7 ist in Ordnung |
| Zugriff des Bekannten | VPN-Client auf seiner Seite ist kein Problem |

## Entscheidung

**Gerät:** ASUS Ascent GX10 (DGX-Spark-Klasse), 128 GB unified memory, 1 TB SSD, Artikelnummer 90MS0371-M00030.

**Betriebssystem:** DGX OS (vorinstalliert, von NVIDIA gepflegtes Ubuntu mit CUDA-Stack und Docker).

**Warum dieses Gerät:**

- 128 GB Speicher lassen die Modellgröße offen. Modelle bis 30B laufen locker, gpt-oss-120b passt komplett in den Speicher. Eine RTX 5090 wäre bei 32 GB fix gedeckelt.
- NVIDIA-Ökosystem mit CUDA, Linux-nativ.
- Sehr leise und im Leerlauf sparsam, daher gut für Dauerbetrieb geeignet.
- Passt ins Budget mit Luft für Zubehör.

**Bekannte Schwäche:** Die Speicherbandbreite ist deutlich niedriger als bei einer RTX 5090. Bei kleinen Modellen, die in 32 GB passen würden, wäre die 5090 etwa zwei- bis dreimal schneller. Bei großen Modellen, die eine 5090 gar nicht laden kann, gewinnt der Spark automatisch. Für einen Nutzer plus gelegentlich einen zweiten reicht die Geschwindigkeit gut aus.

## Eckdaten

| Merkmal | Wert |
|---|---|
| Preis 128 GB / 1 TB SSD | ca. 4.000 bis 5.100 € je nach Händler |
| Preis 128 GB / 2 TB SSD | ab ca. 5.500 € |
| Leistungsaufnahme Leerlauf / Volllast | ca. 45 W / ca. 140 bis 195 W |
| Lautstärke Leerlauf / Volllast (NVIDIA-Angabe) | 13 dB / 29 dB |
| Speicherbandbreite | ca. 273 GB/s |
| gpt-oss-120b Ausgabegeschwindigkeit | ca. 12 bis 39 Token/s je nach Software-Stack |
| Prozessor-Architektur | ARM64 (aarch64), kein x86 |

Die Händlerpreise schwanken stark und ändern sich laufend. Vor dem Kauf einen Preisvergleich ansehen. Die 1-TB-Variante reicht für den Start, ein 120B-Modell belegt etwa 65 GB.

## Verglichene Alternativen

| Klasse | Gerät | Speicher | Grobpreis | Stärke | Schwäche |
|---|---|---|---|---|---|
| Einstieg | PC mit RTX 5090 | 32 GB VRAM | ca. 3.000 € komplett | Sehr schnell bei Modellen bis ~30B, Bildgenerierung | Große Modelle passen nicht |
| Günstig viel Speicher | Mini-PC mit AMD Ryzen AI Max+ 395 (Strix Halo) | 128 GB unified | ca. 2.000 bis 2.700 € | Billigster Weg zu 128 GB | Langsame Verarbeitung langer Eingaben, kein CUDA |
| NVIDIA-Mittelklasse (gewählt) | DGX Spark / ASUS Ascent GX10 | 128 GB unified | ca. 4.000 bis 5.100 € | CUDA, Linux, leise, clusterbar | Mittlere Bandbreite |
| Apple | Mac Studio M5 Max / M5 Ultra | 96 bis 512 GB unified | ca. 4.000 bis über 12.000 € | Schnellste Einzelnutzer-Box für große Modelle | Kein CUDA, kein Linux |
| Profi | PC mit RTX PRO 6000 Blackwell | 96 GB VRAM | ca. 10.000 € | Alles, was NVIDIA kann, mit viel Speicher | Preis, Stromverbrauch |

**Grundregel:** Die Speichermenge entscheidet, welche Modelle überhaupt laufen. Die Speicherbandbreite entscheidet, wie schnell eine einzelne Antwort kommt. Rechenleistung entscheidet, wie schnell lange Eingaben verarbeitet werden und wie viele Nutzer parallel gehen.

## Software-Stack

| Baustein | Werkzeug | Zweck |
|---|---|---|
| Modell-Server | Ollama | Lädt Modelle und bietet eine OpenAI-kompatible Schnittstelle |
| Oberfläche | Open WebUI (Docker) | Chat-Frontend mit Benutzerkonten, auch für den Bekannten |
| Fernzugriff | Tailscale | Privates VPN, nichts ist öffentlich im Internet sichtbar |
| Coding-Anbindung | VS Code mit Continue (optional) | Nutzt die Ollama-Schnittstelle direkt |

**Modelle zum Start:** gpt-oss-20b (Test), gpt-oss-120b (Hauptmodell), Qwen3-Coder (Coding). Weitere Kandidaten: Qwen3, Gemma 3, Llama 4, DeepSeek.

## Freigabe an den Bekannten

1. Der Bekannte legt ein eigenes Tailscale-Konto an und installiert den Client.
2. Ich teile das Gerät per Tailscale-Freigabe mit seinem Konto.
3. Ich lege ihm ein Konto in Open WebUI an und schalte die offene Registrierung ab.
4. Er öffnet Open WebUI über die Tailscale-Adresse im Browser.

Das funktioniert auch hinter österreichischen Providern mit Carrier-Grade-NAT ohne Portfreigabe am Router. Der Ollama-Port wird niemals direkt ins Internet freigegeben, er hat keine Authentifizierung.

## ToDo-Übersicht

### Hardware

1. ASUS Ascent GX10, 128 GB, 1 TB SSD bestellen
2. Netzwerkkabel zum Router (kabelgebunden, kein WLAN im Dauerbetrieb)
3. Monitor, Tastatur und Maus nur für die Ersteinrichtung

### Software auf dem Gerät

4. DGX OS aktualisieren, SSH aktivieren
5. Feste IP-Adresse im Router reservieren
6. Tailscale installieren und anmelden
7. Ollama installieren, gpt-oss-20b als Test laden
8. Open WebUI als Docker-Container starten, Admin-Konto anlegen
9. gpt-oss-120b und Qwen3-Coder laden
10. Autostart aller Dienste nach Neustart prüfen

### Eigene Clients

11. Tailscale auf Laptop oder PC installieren
12. Open WebUI über die Tailscale-Adresse im Browser öffnen
13. Optional: Coding-Tools auf die Ollama-Schnittstelle zeigen lassen

### Freigabe

14. Bekannter: Tailscale-Konto und Client
15. Gerät per Tailscale-Freigabe teilen
16. Open-WebUI-Konto für den Bekannten anlegen, Registrierung abschalten

### Betrieb

17. Automatische Sicherheitsupdates einschalten
18. Monatlich Ollama und Open WebUI aktualisieren, Modelle prüfen

## Stolperfallen

- **ARM64:** Ollama, llama.cpp, vLLM und Docker laufen, aber manche Nischensoftware gibt es nicht für ARM. Bildgenerierung (ComfyUI) braucht etwas mehr Handarbeit.
- **Ersteinrichtung:** Erwartet entweder Monitor und Tastatur oder die Einrichtung über ein temporäres WLAN vom Handy aus. Monitor ist der einfachere Weg.
- **Kein offener Port:** Alle Zugriffe laufen nur über Tailscale.
- **Speicher bei zwei Nutzern:** Zwei verschiedene große Modelle gleichzeitig konkurrieren um den Speicher. Ein gemeinsames Standardmodell vermeidet das.
- **Upload-Bandbreite:** Begrenzt, wie flüssig der Bekannte Antworten bekommt. Für reinen Text reicht fast jeder Anschluss.
- **Quantisierung:** 4-Bit-Modelle sind der Normalfall. Speicherbedarf grob: Parameter in Milliarden mal 0,6 GB plus Kontext.
- **Preisschwankung:** Händlerpreise für dasselbe Gerät weichen um mehr als 1.000 € voneinander ab.

## Nächster Schritt

Schritt 1: Bestellung des ASUS Ascent GX10 (128 GB, 1 TB SSD, 90MS0371-M00030) und eines Netzwerkkabels in passender Länge zum Router.

## Quellen

- [Context Studios: Local AI Hardware Guide 2026](https://www.contextstudios.ai/blog/local-ai-hardware-guide-2026.md)
- [Fungies: 7 Best Hardware Options for Running Local LLMs in 2026](https://fungies.io/?p=40550)
- [Apple Newsroom: Mac Studio mit M5 Max und M5 Ultra](https://www.apple.com/newsroom/2026/08/apple-introduces-new-mac-studio-with-m5-max-and-m5-ultra/)
- [Heise Preisvergleich: ASUS Ascent GX10 128GB/1TB](https://preisvergleich.heise.de/asus-ascent-gx10-gg0003bn-90ms0371-m00030-a3551306.html)
- [Geizhals: ASUS Ascent GX10 GG0003BN](https://geizhals.de/asus-ascent-gx10-gg0003bn-90ms0371-m00030-a3551306.html)
- [Notebookcheck: ASUS Ascent GX10 Vorstellung](https://www.notebookcheck.com/Ascent-GX10-Asus-packt-1-000-Teraflops-in-kompaktes-Gehaeuse-mit-Nvidia-Chip-und-Erweiterungsmoeglichkeit.1139886.0.html)
- [StarryHope: NVIDIA DGX Spark Daten](https://www.starryhope.com/minipcs/models/nvidia-dgx-spark/)
- [AIMultiple: DGX Spark Alternativen und Benchmarks](https://research.aimultiple.com/dgx-spark-alternatives)
- [Open WebUI: Sharing](https://docs.openwebui.com/getting-started/sharing.md)
- [Open WebUI: HTTPS mit Tailscale](https://docs.openwebui.com/reference/https/tailscale.md)
- [KDnuggets: Local LLMs remote via Tailscale](https://www.kdnuggets.com/accessing-local-llms-remotely-using-tailscale-a-step-by-step-guide)
