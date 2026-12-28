"""FactoryLens PanelUSB 2.0. Hanya untuk uji meja tanpa kamera."""
import argparse
import time
import serial

def run(port):
    with serial.Serial(port, 115200, timeout=0.05, write_timeout=0.5) as usb:
        print("Tunggu SERVIS di OLED. Kontrol dari keypad. Keluar dengan Ctrl+C.")
        try:
            while True:
                usb.write(b"S SERVIS\n")
                time.sleep(0.2)
                if usb.in_waiting:
                    line=usb.readline().decode("ascii","ignore").strip()
                    if line.startswith("ERR "):
                        raise RuntimeError(line)
        except KeyboardInterrupt:
            usb.write(b"S END\n")
            usb.flush()
            raise
        except Exception:
            usb.write(b"S GAGAL\n")
            usb.flush()

            raise
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port",required=True)
    try:
        run(parser.parse_args().port)
    except KeyboardInterrupt:
        print("Servis selesai. Putus daya beban.")
    except (serial.SerialException,RuntimeError) as err:
        raise SystemExit("Periksa port dan panel. "+str(err))
