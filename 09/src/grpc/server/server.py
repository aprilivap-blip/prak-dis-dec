from concurrent import futures
from pathlib import Path
import sqlite3

import grpc

import service_pb2
import service_pb2_grpc


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "departemen-sdm.db"


class SdmService(service_pb2_grpc.SdmServiceServicer):

    def GetSdm(self, request, context):
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT id, npp, nama
            FROM sdm
            WHERE id = ?
            """,
            (request.id,),
        )

        row = cursor.fetchone()
        conn.close()

        if row is None:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("SDM tidak ditemukan")
            return service_pb2.SdmResponse()

        return service_pb2.SdmResponse(
            id=row["id"],
            npp=row["npp"],
            nama=row["nama"],
        )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    service_pb2_grpc.add_SdmServiceServicer_to_server(
        SdmService(),
        server,
    )

    server.add_insecure_port("127.0.0.1:50051")
    server.start()

    print("gRPC Server berjalan pada port 50051")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()