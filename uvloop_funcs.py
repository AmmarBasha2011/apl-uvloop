"""مولّد تلقائياً — مكتبة uvloop لـ APL.

حلقة أحداث سريعة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uvloop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UVLOOP_FUNCS = {
    "يو_في_لوب_جديد_يفينت_لوب": "uvloop.new_event_loop",
    "يو_في_لوب_شغّل": "uvloop.run",
    "يو_في_لوب_لوب": "uvloop.Loop",
    "يو_في_لوب_لوب_SSL_بروتوكول": "uvloop.loop.SSLProtocol",
    "يو_في_لوب_لوب_SSL_بروتوكول_باوس_وريتينج": "uvloop.loop.SSLProtocol.pause_writing",
    "يو_في_لوب_لوب_SSL_بروتوكول_بوفير_وبداتيد": "uvloop.loop.SSLProtocol.buffer_updated",
    "يو_في_لوب_لوب_SSL_بروتوكول_جلب_بوفير": "uvloop.loop.SSLProtocol.get_buffer",
    "يو_في_لوب_لوب_SSL_بروتوكول_ريسوم_وريتينج": "uvloop.loop.SSLProtocol.resume_writing",
    "يو_في_لوب_لوب_SSL_بروتوكول_كونيكتيون_لوست": "uvloop.loop.SSLProtocol.connection_lost",
    "يو_في_لوب_لوب_SSL_بروتوكول_كونيكتيون_ماد": "uvloop.loop.SSLProtocol.connection_made",
    "يو_في_لوب_لوب_SSL_بروتوكول_يوف_ريسيفيد": "uvloop.loop.SSLProtocol.eof_received",
    "يو_في_لوب_لوب_TCP_ترانسبورت": "uvloop.loop.TCPTransport",
    "يو_في_لوب_لوب_TCP_ترانسبورت_جلب_يكسترا_معلومات": "uvloop.loop.TCPTransport.get_extra_info",
    "يو_في_لوب_لوب_TCP_سيرفير": "uvloop.loop.TCPServer",
    "يو_في_لوب_لوب_UDP_ترانسبورت": "uvloop.loop.UDPTransport",
    "يو_في_لوب_لوب_UDP_ترانسبورت_سيندتو": "uvloop.loop.UDPTransport.sendto",
    "يو_في_لوب_لوب_UVFS_يفينت": "uvloop.loop.UVFSEvent",
    "يو_في_لوب_لوب_UVFS_يفينت_كانسيل": "uvloop.loop.UVFSEvent.cancel",
    "يو_في_لوب_لوب_UVFS_يفينت_كانسيليد": "uvloop.loop.UVFSEvent.cancelled",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت": "uvloop.loop.UVBaseTransport",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_أغلق": "uvloop.loop.UVBaseTransport.close",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_ابورت": "uvloop.loop.UVBaseTransport.abort",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_اكتب_بوفير_حجم": "uvloop.loop.UVBaseTransport.get_write_buffer_size",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_اكتب_بوفير_ليميتس": "uvloop.loop.UVBaseTransport.get_write_buffer_limits",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_بروتوكول": "uvloop.loop.UVBaseTransport.get_protocol",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_يكسترا_معلومات": "uvloop.loop.UVBaseTransport.get_extra_info",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_ضبط_اكتب_بوفير_ليميتس": "uvloop.loop.UVBaseTransport.set_write_buffer_limits",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_ضبط_بروتوكول": "uvloop.loop.UVBaseTransport.set_protocol",
    "يو_في_لوب_لوب_UV_أساس_ترانسبورت_هل_كلوسينج": "uvloop.loop.UVBaseTransport.is_closing",
    "يو_في_لوب_لوب_UV_اسينك": "uvloop.loop.UVAsync",
    "يو_في_لوب_لوب_UV_بروسيس": "uvloop.loop.UVProcess",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت": "uvloop.loop.UVProcessTransport",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_أغلق": "uvloop.loop.UVProcessTransport.close",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_تيرمينات": "uvloop.loop.UVProcessTransport.terminate",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بروتوكول": "uvloop.loop.UVProcessTransport.get_protocol",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بيب_ترانسبورت": "uvloop.loop.UVProcessTransport.get_pipe_transport",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بيد": "uvloop.loop.UVProcessTransport.get_pid",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_ريتورنكود": "uvloop.loop.UVProcessTransport.get_returncode",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_يكسترا_معلومات": "uvloop.loop.UVProcessTransport.get_extra_info",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_سيند_سيجنال": "uvloop.loop.UVProcessTransport.send_signal",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_ضبط_بروتوكول": "uvloop.loop.UVProcessTransport.set_protocol",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_كيل": "uvloop.loop.UVProcessTransport.kill",
    "يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_هل_كلوسينج": "uvloop.loop.UVProcessTransport.is_closing",
    "يو_في_لوب_لوب_UV_بول": "uvloop.loop.UVPoll",
    "يو_في_لوب_لوب_UV_تدفق": "uvloop.loop.UVStream",
    "يو_في_لوب_لوب_UV_تدفق_اكتب": "uvloop.loop.UVStream.write",
    "يو_في_لوب_لوب_UV_تدفق_اكتب_يوف": "uvloop.loop.UVStream.write_eof",
    "يو_في_لوب_لوب_UV_تدفق_باوس_ريدينج": "uvloop.loop.UVStream.pause_reading",
    "يو_في_لوب_لوب_UV_تدفق_ريسوم_ريدينج": "uvloop.loop.UVStream.resume_reading",
    "يو_في_لوب_لوب_UV_تدفق_سيرفير": "uvloop.loop.UVStreamServer",
    "يو_في_لوب_لوب_UV_تدفق_كان_اكتب_يوف": "uvloop.loop.UVStream.can_write_eof",
    "يو_في_لوب_لوب_UV_تدفق_هل_ريدينج": "uvloop.loop.UVStream.is_reading",
    "يو_في_لوب_لوب_UV_تدفق_وريتيلينيس": "uvloop.loop.UVStream.writelines",
    "يو_في_لوب_لوب_UV_تشيك": "uvloop.loop.UVCheck",
    "يو_في_لوب_لوب_UV_تيمير": "uvloop.loop.UVTimer",
    "يو_في_لوب_لوب_UV_ريكويست": "uvloop.loop.UVRequest",
    "يو_في_لوب_لوب_UV_سوكيت_هاندل": "uvloop.loop.UVSocketHandle",
    "يو_في_لوب_لوب_UV_هاندل": "uvloop.loop.UVHandle",
    "يو_في_لوب_لوب_UV_يدل": "uvloop.loop.UVIdle",
    "يو_في_لوب_لوب_ادر_معلومات": "uvloop.loop.AddrInfo",
    "يو_في_لوب_لوب_ادر_معلومات_ريكويست": "uvloop.loop.AddrInfoRequest",
    "يو_في_لوب_لوب_اسم_معلومات_ريكويست": "uvloop.loop.NameInfoRequest",
    "يو_في_لوب_لوب_اقرأ_سوبروسيس_بيب_بروتو": "uvloop.loop.ReadSubprocessPipeProto",
    "يو_في_لوب_لوب_اقرأ_سوبروسيس_بيب_بروتو_بيانات_ريسيفيد": "uvloop.loop.ReadSubprocessPipeProto.data_received",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت": "uvloop.loop.ReadUnixTransport",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_ابورت": "uvloop.loop.ReadUnixTransport.abort",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_اكتب": "uvloop.loop.ReadUnixTransport.write",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_اكتب_يوف": "uvloop.loop.ReadUnixTransport.write_eof",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_جلب_اكتب_بوفير_حجم": "uvloop.loop.ReadUnixTransport.get_write_buffer_size",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_جلب_اكتب_بوفير_ليميتس": "uvloop.loop.ReadUnixTransport.get_write_buffer_limits",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_ضبط_اكتب_بوفير_ليميتس": "uvloop.loop.ReadUnixTransport.set_write_buffer_limits",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_كان_اكتب_يوف": "uvloop.loop.ReadUnixTransport.can_write_eof",
    "يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_وريتيلينيس": "uvloop.loop.ReadUnixTransport.writelines",
    "يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو": "uvloop.loop.WriteSubprocessPipeProto",
    "يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_باوس_وريتينج": "uvloop.loop.WriteSubprocessPipeProto.pause_writing",
    "يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_ريسوم_وريتينج": "uvloop.loop.WriteSubprocessPipeProto.resume_writing",
    "يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_كونيكتيون_لوست": "uvloop.loop.WriteSubprocessPipeProto.connection_lost",
    "يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_كونيكتيون_ماد": "uvloop.loop.WriteSubprocessPipeProto.connection_made",
    "يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت": "uvloop.loop.WriteUnixTransport",
    "يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت_باوس_ريدينج": "uvloop.loop.WriteUnixTransport.pause_reading",
    "يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت_ريسوم_ريدينج": "uvloop.loop.WriteUnixTransport.resume_reading",
    "يو_في_لوب_لوب_الأقل_حديثاً_ذاكرة_مؤقتة": "uvloop.loop.LruCache",
    "يو_في_لوب_لوب_بسيودو_سوكيت": "uvloop.loop.PseudoSocket",
    "يو_في_لوب_لوب_بسيودو_سوكيت_أغلق": "uvloop.loop.PseudoSocket.close",
    "يو_في_لوب_لوب_بسيودو_سوكيت_اكسيبت": "uvloop.loop.PseudoSocket.accept",
    "يو_في_لوب_لوب_بسيودو_سوكيت_بيند": "uvloop.loop.PseudoSocket.bind",
    "يو_في_لوب_لوب_بسيودو_سوكيت_جلب_ينهيريتابل": "uvloop.loop.PseudoSocket.get_inheritable",
    "يو_في_لوب_لوب_بسيودو_سوكيت_جيتبيرنام": "uvloop.loop.PseudoSocket.getpeername",
    "يو_في_لوب_لوب_بسيودو_سوكيت_جيتسوكنام": "uvloop.loop.PseudoSocket.getsockname",
    "يو_في_لوب_لوب_بسيودو_سوكيت_جيتسوكوبت": "uvloop.loop.PseudoSocket.getsockopt",
    "يو_في_لوب_لوب_بسيودو_سوكيت_جيتيمياوت": "uvloop.loop.PseudoSocket.gettimeout",
    "يو_في_لوب_لوب_بسيودو_سوكيت_دوب": "uvloop.loop.PseudoSocket.dup",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ديتاتش": "uvloop.loop.PseudoSocket.detach",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكف": "uvloop.loop.PseudoSocket.recv",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكف_ينتو": "uvloop.loop.PseudoSocket.recv_into",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكفروم": "uvloop.loop.PseudoSocket.recvfrom",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكفروم_ينتو": "uvloop.loop.PseudoSocket.recvfrom_into",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكفمسج": "uvloop.loop.PseudoSocket.recvmsg",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ريكفمسج_ينتو": "uvloop.loop.PseudoSocket.recvmsg_into",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيتبلوكينج": "uvloop.loop.PseudoSocket.setblocking",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيتسوكوبت": "uvloop.loop.PseudoSocket.setsockopt",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيتيمياوت": "uvloop.loop.PseudoSocket.settimeout",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيند": "uvloop.loop.PseudoSocket.send",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيندال": "uvloop.loop.PseudoSocket.sendall",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيندتو": "uvloop.loop.PseudoSocket.sendto",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيندفيل": "uvloop.loop.PseudoSocket.sendfile",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيندمسج": "uvloop.loop.PseudoSocket.sendmsg",
    "يو_في_لوب_لوب_بسيودو_سوكيت_سيندمسج_افالج": "uvloop.loop.PseudoSocket.sendmsg_afalg",
    "يو_في_لوب_لوب_بسيودو_سوكيت_شار": "uvloop.loop.PseudoSocket.share",
    "يو_في_لوب_لوب_بسيودو_سوكيت_شوتدون": "uvloop.loop.PseudoSocket.shutdown",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ضبط_ينهيريتابل": "uvloop.loop.PseudoSocket.set_inheritable",
    "يو_في_لوب_لوب_بسيودو_سوكيت_فيلينو": "uvloop.loop.PseudoSocket.fileno",
    "يو_في_لوب_لوب_بسيودو_سوكيت_كونيكت": "uvloop.loop.PseudoSocket.connect",
    "يو_في_لوب_لوب_بسيودو_سوكيت_كونيكت_يكس": "uvloop.loop.PseudoSocket.connect_ex",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ليستين": "uvloop.loop.PseudoSocket.listen",
    "يو_في_لوب_لوب_بسيودو_سوكيت_ماكيفيل": "uvloop.loop.PseudoSocket.makefile",
    "يو_في_لوب_لوب_بسيودو_سوكيت_يوكتل": "uvloop.loop.PseudoSocket.ioctl",
    "يو_في_لوب_لوب_تيمير_هاندل": "uvloop.loop.TimerHandle",
    "يو_في_لوب_لوب_تيمير_هاندل_كانسيل": "uvloop.loop.TimerHandle.cancel",
    "يو_في_لوب_لوب_تيمير_هاندل_كانسيليد": "uvloop.loop.TimerHandle.cancelled",
    "يو_في_لوب_لوب_تيمير_هاندل_وهين": "uvloop.loop.TimerHandle.when",
    "يو_في_لوب_لوب_سوك_ادر_هولدير": "uvloop.loop.SockAddrHolder",
    "يو_في_لوب_لوب_سيرفير": "uvloop.loop.Server",
    "يو_في_لوب_لوب_سيرفير_أغلق": "uvloop.loop.Server.close",
    "يو_في_لوب_لوب_سيرفير_انتظار_كلوسيد": "uvloop.loop.Server.wait_closed",
    "يو_في_لوب_لوب_سيرفير_بدء_سيرفينج": "uvloop.loop.Server.start_serving",
    "يو_في_لوب_لوب_سيرفير_جلب_لوب": "uvloop.loop.Server.get_loop",
    "يو_في_لوب_لوب_سيرفير_سيرف_فوريفير": "uvloop.loop.Server.serve_forever",
    "يو_في_لوب_لوب_سيرفير_هل_سيرفينج": "uvloop.loop.Server.is_serving",
    "يو_في_لوب_لوب_لوب": "uvloop.loop.Loop",
    "يو_في_لوب_لوب_لوب_أضف_ريدير": "uvloop.loop.Loop.add_reader",
    "يو_في_لوب_لوب_لوب_أضف_سيجنال_هاندلير": "uvloop.loop.Loop.add_signal_handler",
    "يو_في_لوب_لوب_لوب_أضف_وريتير": "uvloop.loop.Loop.add_writer",
    "يو_في_لوب_لوب_لوب_أغلق": "uvloop.loop.Loop.close",
    "يو_في_لوب_لوب_لوب_إنشاء_تاسك": "uvloop.loop.Loop.create_task",
    "يو_في_لوب_لوب_لوب_إنشاء_داتاجرام_يندبوينت": "uvloop.loop.Loop.create_datagram_endpoint",
    "يو_في_لوب_لوب_لوب_إنشاء_سيرفير": "uvloop.loop.Loop.create_server",
    "يو_في_لوب_لوب_لوب_إنشاء_فوتور": "uvloop.loop.Loop.create_future",
    "يو_في_لوب_لوب_لوب_إنشاء_كونيكتيون": "uvloop.loop.Loop.create_connection",
    "يو_في_لوب_لوب_لوب_إنشاء_ونيكس_سيرفير": "uvloop.loop.Loop.create_unix_server",
    "يو_في_لوب_لوب_لوب_إنشاء_ونيكس_كونيكتيون": "uvloop.loop.Loop.create_unix_connection",
    "يو_في_لوب_لوب_لوب_إيقاف": "uvloop.loop.Loop.stop",
    "يو_في_لوب_لوب_لوب_احذف_ريدير": "uvloop.loop.Loop.remove_reader",
    "يو_في_لوب_لوب_لوب_احذف_سيجنال_هاندلير": "uvloop.loop.Loop.remove_signal_handler",
    "يو_في_لوب_لوب_لوب_احذف_وريتير": "uvloop.loop.Loop.remove_writer",
    "يو_في_لوب_لوب_لوب_استدعاء_استثناء_هاندلير": "uvloop.loop.Loop.call_exception_handler",
    "يو_في_لوب_لوب_لوب_استدعاء_سون": "uvloop.loop.Loop.call_soon",
    "يو_في_لوب_لوب_لوب_استدعاء_سون_ثريدساف": "uvloop.loop.Loop.call_soon_threadsafe",
    "يو_في_لوب_لوب_لوب_استدعاء_عند": "uvloop.loop.Loop.call_at",
    "يو_في_لوب_لوب_لوب_استدعاء_لاتير": "uvloop.loop.Loop.call_later",
    "يو_في_لوب_لوب_لوب_افتراضي_استثناء_هاندلير": "uvloop.loop.Loop.default_exception_handler",
    "يو_في_لوب_لوب_لوب_بدء_تلس": "uvloop.loop.Loop.start_tls",
    "يو_في_لوب_لوب_لوب_جلب_استثناء_هاندلير": "uvloop.loop.Loop.get_exception_handler",
    "يو_في_لوب_لوب_لوب_جلب_تاسك_فاكتوري": "uvloop.loop.Loop.get_task_factory",
    "يو_في_لوب_لوب_لوب_جلب_ديبوج": "uvloop.loop.Loop.get_debug",
    "يو_في_لوب_لوب_لوب_جيتادرينفو": "uvloop.loop.Loop.getaddrinfo",
    "يو_في_لوب_لوب_لوب_جيتنامينفو": "uvloop.loop.Loop.getnameinfo",
    "يو_في_لوب_لوب_لوب_سوبروسيس_شيل": "uvloop.loop.Loop.subprocess_shell",
    "يو_في_لوب_لوب_لوب_سوبروسيس_يكسيك": "uvloop.loop.Loop.subprocess_exec",
    "يو_في_لوب_لوب_لوب_سوك_اكسيبت": "uvloop.loop.Loop.sock_accept",
    "يو_في_لوب_لوب_لوب_سوك_ريكف": "uvloop.loop.Loop.sock_recv",
    "يو_في_لوب_لوب_لوب_سوك_ريكف_ينتو": "uvloop.loop.Loop.sock_recv_into",
    "يو_في_لوب_لوب_لوب_سوك_ريكفروم": "uvloop.loop.Loop.sock_recvfrom",
    "يو_في_لوب_لوب_لوب_سوك_ريكفروم_ينتو": "uvloop.loop.Loop.sock_recvfrom_into",
    "يو_في_لوب_لوب_لوب_سوك_سيندال": "uvloop.loop.Loop.sock_sendall",
    "يو_في_لوب_لوب_لوب_سوك_سيندتو": "uvloop.loop.Loop.sock_sendto",
    "يو_في_لوب_لوب_لوب_سوك_كونيكت": "uvloop.loop.Loop.sock_connect",
    "يو_في_لوب_لوب_لوب_شغّل_فوريفير": "uvloop.loop.Loop.run_forever",
    "يو_في_لوب_لوب_لوب_شغّل_ونتيل_كومبليت": "uvloop.loop.Loop.run_until_complete",
    "يو_في_لوب_لوب_لوب_شغّل_ين_يكسيكوتور": "uvloop.loop.Loop.run_in_executor",
    "يو_في_لوب_لوب_لوب_شوتدون_اسينكجينس": "uvloop.loop.Loop.shutdown_asyncgens",
    "يو_في_لوب_لوب_لوب_شوتدون_افتراضي_يكسيكوتور": "uvloop.loop.Loop.shutdown_default_executor",
    "يو_في_لوب_لوب_لوب_ضبط_استثناء_هاندلير": "uvloop.loop.Loop.set_exception_handler",
    "يو_في_لوب_لوب_لوب_ضبط_افتراضي_يكسيكوتور": "uvloop.loop.Loop.set_default_executor",
    "يو_في_لوب_لوب_لوب_ضبط_تاسك_فاكتوري": "uvloop.loop.Loop.set_task_factory",
    "يو_في_لوب_لوب_لوب_ضبط_ديبوج": "uvloop.loop.Loop.set_debug",
    "يو_في_لوب_لوب_لوب_كونيكت_اقرأ_بيب": "uvloop.loop.Loop.connect_read_pipe",
    "يو_في_لوب_لوب_لوب_كونيكت_اكتب_بيب": "uvloop.loop.Loop.connect_write_pipe",
    "يو_في_لوب_لوب_لوب_كونيكت_اكسيبتيد_سوكيت": "uvloop.loop.Loop.connect_accepted_socket",
    "يو_في_لوب_لوب_لوب_هل_رونينج": "uvloop.loop.Loop.is_running",
    "يو_في_لوب_لوب_لوب_هل_كلوسيد": "uvloop.loop.Loop.is_closed",
    "يو_في_لوب_لوب_لوب_وقت": "uvloop.loop.Loop.time",
    "يو_في_لوب_لوب_ملف_سيستيم_يفينت": "uvloop.loop.FileSystemEvent",
    "يو_في_لوب_لوب_هاندل": "uvloop.loop.Handle",
    "يو_في_لوب_لوب_هاندل_كانسيل": "uvloop.loop.Handle.cancel",
    "يو_في_لوب_لوب_هاندل_كانسيليد": "uvloop.loop.Handle.cancelled",
    "يو_في_لوب_لوب_ونيكس_ترانسبورت": "uvloop.loop.UnixTransport",
    "يو_في_لوب_لوب_ونيكس_سيرفير": "uvloop.loop.UnixServer",
}

UVLOOP_CONSTS = {
    "يو_في_لوب_لوب_ملف_سيستيم_يفينت_تشانج": "uvloop.loop.FileSystemEvent.CHANGE",
    "يو_في_لوب_لوب_ملف_سيستيم_يفينت_رينام": "uvloop.loop.FileSystemEvent.RENAME",
    "يو_في_لوب_لوب_ملف_سيستيم_يفينت_رينام_تشانج": "uvloop.loop.FileSystemEvent.RENAME_CHANGE",
}

IMPORT_MODULES = ['uvloop', 'uvloop.loop']
IMPORT_CHECK = r"(?<![\w.])(?:uvloop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UVLOOP_HELP = [
    "# uvloop - حلقة أحداث سريعة",
]

_UVLOOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uvloop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UVLOOP_CONSTS:
        return UVLOOP_CONSTS[word]
    if word in UVLOOP_FUNCS:
        return UVLOOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UVLOOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UVLOOP_TOKEN.sub(_uvloop_replace, text)
