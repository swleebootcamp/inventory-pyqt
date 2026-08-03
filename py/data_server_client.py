import socket
import ctypes


class BackendFrameHeader(ctypes.Structure):
    _pack_ = 1

    _fields_ = [
        ("preamble", ctypes.c_uint32), # 0x52504331u
        ("frame_type", ctypes.c_uint32),
        ("payload_size", ctypes.c_uint64),
    ]


class DownloadReqPayloadHeader(ctypes.Structure):
    _pack_ = 1

    _fields_ = [
        ("table_name", ctypes.c_char * 64),
        ("file_name", ctypes.c_char * 255)
    ]

class UploadReqPayloadHeader(ctypes.Structure):
    _pack_ = 1

    _fields_ = [
        ("table_name", ctypes.c_char * 64),
        ("file_name", ctypes.c_char * 255)
    ]

class DeleteReqPayloadHeader(ctypes.Structure):
    _pack_ = 1

    _fields_ = [
        ("table_name", ctypes.c_char * 64),
        ("file_name", ctypes.c_char * 255)
    ]

class DataServerClient:
    def __init__(self, ip, port):
        self.sock_ = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        self.sock_.connect((ip, port))

    def download_request(self, table_name: str, file_name: str) -> bytes:
        # c_array_64_type = ctypes.c_char * 64
        # c_array_255_type = ctypes.c_char * 255

        # c_char_array_table_name = c_array_64_type(*table_name.encode('utf-8'))
        # c_char_array_file_name = c_array_255_type(*file_name.encode('utf-8'))

        drp = DownloadReqPayloadHeader(
            table_name = table_name.encode('utf-8'),
            file_name = file_name.encode('utf-8')
            # table_name = c_char_array_table_name,
            # file_name = c_char_array_file_name,
        )

        bfh = BackendFrameHeader(
            preamble = 0x52504331,
            frame_type = 0,
            payload_size = ctypes.sizeof(DownloadReqPayloadHeader)
        )

        drp_bytes = bytes(drp)
        bfh_bytes = bytes(bfh)

        self.sock_.send(bfh_bytes)
        self.sock_.send(drp_bytes)
        
        bfh_bytes = self.sock_.recv(ctypes.sizeof(BackendFrameHeader))

        new_bfh = BackendFrameHeader.from_buffer_copy(bfh_bytes)
        # print(new_bfh.preamble)
        # print(new_bfh.frame_type)
        # print(new_bfh.payload_size)

        payload = self.sock_.recv(new_bfh.payload_size)
        return payload

    def upload_request(self, table_name: str, file_name: str, payload: bytearray):
        urp = UploadReqPayloadHeader(
            table_name = table_name.encode('utf-8'),
            file_name = file_name.encode('utf-8')
        )

        bfh = BackendFrameHeader(
            preamble = 0x52504331,
            frame_type = 1,
            payload_size = ctypes.sizeof(UploadReqPayloadHeader) + len(payload)
        )

        urp_bytes = bytes(urp)
        bfh_bytes = bytes(bfh)

        self.sock_.send(bfh_bytes)
        self.sock_.send(urp_bytes)
        self.sock_.send(payload)

    def delete_request(self, table_name: str, file_name: str):
        drp = DeleteReqPayloadHeader(
            table_name = table_name.encode('utf-8'),
            file_name = file_name.encode('utf-8')
        )

        bfh = BackendFrameHeader(
            preamble = 0x52504331,
            frame_type = 2,
            payload_size = ctypes.sizeof(DeleteReqPayloadHeader)
        )

        drp_bytes = bytes(drp)
        bfh_bytes = bytes(bfh)

        self.sock_.send(bfh_bytes)
        self.sock_.send(drp_bytes)


    