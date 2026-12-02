import grpc

import service_pb2
import service_pb2_grpc


def run():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.SdmServiceStub(channel)

        ids = [1, 10000]

        for sdm_id in ids:
            request = service_pb2.SdmRequest(id=sdm_id)

            try:
                response = stub.GetSdm(request)

                print("Data SDM berhasil diperoleh:")
                print("ID:", response.id)
                print("NPP:", response.npp)
                print("Nama:", response.nama)

            except grpc.RpcError as error:
                print("Request SDM gagal")
                print("Status:", error.code())
                print("Keterangan:", error.details())

            print("-" * 30)


if __name__ == "__main__":
    run()