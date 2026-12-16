"""
Tugas 4 - Jalur B: Consumer (simulasi modul Kurir/Notifikasi)
Jalankan file ini SEBELUM publisher.py untuk uji normal, atau SESUDAHNYA
untuk membuktikan pesan tetap tersimpan di antrean (asynchronous decoupling).
"""

import pika
import json

QUEUE_NAME = "pembayaran_berhasil"


def callback(ch, method, properties, body):
    try:
        pesan = json.loads(body)
        user_id = pesan["user_id"]
        jumlah = pesan["jumlah"]
        print(
            f"Kurir menerima notifikasi pembayaran untuk {user_id} "
            f"sejumlah {jumlah}"
        )
    except (json.JSONDecodeError, UnicodeDecodeError, KeyError, TypeError) as error:
        print(f"Pesan gagal diproses dan ditolak: {error}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)
        return

    ch.basic_ack(delivery_tag=method.delivery_tag)


def main():
    connection = None
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host="localhost")
        )
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.basic_consume(
            queue=QUEUE_NAME,
            on_message_callback=callback,
            auto_ack=False,
        )
        print(
            "Menunggu event dari antrean 'pembayaran_berhasil'... "
            "(Ctrl+C untuk berhenti)"
        )
        channel.start_consuming()
    except KeyboardInterrupt:
        print("Consumer dihentikan.")
    except pika.exceptions.AMQPConnectionError as error:
        print(f"Gagal terhubung ke RabbitMQ: {error}")
    finally:
        if connection is not None and connection.is_open:
            connection.close()


if __name__ == "__main__":
    main()
