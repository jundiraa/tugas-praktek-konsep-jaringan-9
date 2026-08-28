import socket
import sys
import argparse

host = 'localhost'
data_payload = 2048

def echo_client_input(port):
    # membuat socket object degan TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = (host, port)
    print("Connecting to %s port %s" % server_address)

    # mengawali koneksi dengan server
    sock.connect(server_address)
    try:
        # mengirim data ke server
        # message = "Hello world!!! This will be echoed"
        message = input("Ketikkan input: ")
        print("Sending %s" %message)
        sock.sendall(message.encode('utf-8'))

        # melihat respon
        amount_received = 0
        amount_expected = len(message)
        while amount_received < amount_expected:
            # menerima data, balasan dari server
            data = sock.recv(100)
            amount_received += len(data)
            print("Received: %s" %data.decode('utf-8'))
    except socket.error as e:
        print("Socked error: %s" %str(e))
    except Exception as e:
        print("Other error: %s" %str(e))
    finally:
        print("Closing connection to the server")
        sock.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Sockekt Server Example')
    parser.add_argument('--port', action="store", dest="port", type=int, required=True)
    given_args = parser.parse_args()
    port = given_args.port
    echo_client_input(port)