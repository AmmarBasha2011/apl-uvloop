# مكتبة uvloop للغة APL

حلقة أحداث سريعة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `uvloop`.

## التثبيت

```
عمار مكتبة تحميل uvloop
```

أو من داخل مشروعك:

```apl
استورد uvloop
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `uvloop`، فلازم تكون متسطبة:

```
pip install uvloop
```

## الكلمات اللي بتضيفها

**191 عنصراً عربياً** (الدوال: 188، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يو_في_لوب_جديد_يفينت_لوب` | `uvloop.new_event_loop` | دالة |
| `يو_في_لوب_شغّل` | `uvloop.run` | دالة |
| `يو_في_لوب_لوب` | `uvloop.Loop` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول` | `uvloop.loop.SSLProtocol` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_باوس_وريتينج` | `uvloop.loop.SSLProtocol.pause_writing` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_بوفير_وبداتيد` | `uvloop.loop.SSLProtocol.buffer_updated` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_جلب_بوفير` | `uvloop.loop.SSLProtocol.get_buffer` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_ريسوم_وريتينج` | `uvloop.loop.SSLProtocol.resume_writing` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_كونيكتيون_لوست` | `uvloop.loop.SSLProtocol.connection_lost` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_كونيكتيون_ماد` | `uvloop.loop.SSLProtocol.connection_made` | دالة |
| `يو_في_لوب_لوب_SSL_بروتوكول_يوف_ريسيفيد` | `uvloop.loop.SSLProtocol.eof_received` | دالة |
| `يو_في_لوب_لوب_TCP_ترانسبورت` | `uvloop.loop.TCPTransport` | دالة |
| `يو_في_لوب_لوب_TCP_ترانسبورت_جلب_يكسترا_معلومات` | `uvloop.loop.TCPTransport.get_extra_info` | دالة |
| `يو_في_لوب_لوب_TCP_سيرفير` | `uvloop.loop.TCPServer` | دالة |
| `يو_في_لوب_لوب_UDP_ترانسبورت` | `uvloop.loop.UDPTransport` | دالة |
| `يو_في_لوب_لوب_UDP_ترانسبورت_سيندتو` | `uvloop.loop.UDPTransport.sendto` | دالة |
| `يو_في_لوب_لوب_UVFS_يفينت` | `uvloop.loop.UVFSEvent` | دالة |
| `يو_في_لوب_لوب_UVFS_يفينت_كانسيل` | `uvloop.loop.UVFSEvent.cancel` | دالة |
| `يو_في_لوب_لوب_UVFS_يفينت_كانسيليد` | `uvloop.loop.UVFSEvent.cancelled` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت` | `uvloop.loop.UVBaseTransport` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_أغلق` | `uvloop.loop.UVBaseTransport.close` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_ابورت` | `uvloop.loop.UVBaseTransport.abort` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_اكتب_بوفير_حجم` | `uvloop.loop.UVBaseTransport.get_write_buffer_size` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_اكتب_بوفير_ليميتس` | `uvloop.loop.UVBaseTransport.get_write_buffer_limits` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_بروتوكول` | `uvloop.loop.UVBaseTransport.get_protocol` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_جلب_يكسترا_معلومات` | `uvloop.loop.UVBaseTransport.get_extra_info` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_ضبط_اكتب_بوفير_ليميتس` | `uvloop.loop.UVBaseTransport.set_write_buffer_limits` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_ضبط_بروتوكول` | `uvloop.loop.UVBaseTransport.set_protocol` | دالة |
| `يو_في_لوب_لوب_UV_أساس_ترانسبورت_هل_كلوسينج` | `uvloop.loop.UVBaseTransport.is_closing` | دالة |
| `يو_في_لوب_لوب_UV_اسينك` | `uvloop.loop.UVAsync` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس` | `uvloop.loop.UVProcess` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت` | `uvloop.loop.UVProcessTransport` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_أغلق` | `uvloop.loop.UVProcessTransport.close` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_تيرمينات` | `uvloop.loop.UVProcessTransport.terminate` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بروتوكول` | `uvloop.loop.UVProcessTransport.get_protocol` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بيب_ترانسبورت` | `uvloop.loop.UVProcessTransport.get_pipe_transport` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_بيد` | `uvloop.loop.UVProcessTransport.get_pid` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_ريتورنكود` | `uvloop.loop.UVProcessTransport.get_returncode` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_جلب_يكسترا_معلومات` | `uvloop.loop.UVProcessTransport.get_extra_info` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_سيند_سيجنال` | `uvloop.loop.UVProcessTransport.send_signal` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_ضبط_بروتوكول` | `uvloop.loop.UVProcessTransport.set_protocol` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_كيل` | `uvloop.loop.UVProcessTransport.kill` | دالة |
| `يو_في_لوب_لوب_UV_بروسيس_ترانسبورت_هل_كلوسينج` | `uvloop.loop.UVProcessTransport.is_closing` | دالة |
| `يو_في_لوب_لوب_UV_بول` | `uvloop.loop.UVPoll` | دالة |
| `يو_في_لوب_لوب_UV_تدفق` | `uvloop.loop.UVStream` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_اكتب` | `uvloop.loop.UVStream.write` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_اكتب_يوف` | `uvloop.loop.UVStream.write_eof` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_باوس_ريدينج` | `uvloop.loop.UVStream.pause_reading` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_ريسوم_ريدينج` | `uvloop.loop.UVStream.resume_reading` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_سيرفير` | `uvloop.loop.UVStreamServer` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_كان_اكتب_يوف` | `uvloop.loop.UVStream.can_write_eof` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_هل_ريدينج` | `uvloop.loop.UVStream.is_reading` | دالة |
| `يو_في_لوب_لوب_UV_تدفق_وريتيلينيس` | `uvloop.loop.UVStream.writelines` | دالة |
| `يو_في_لوب_لوب_UV_تشيك` | `uvloop.loop.UVCheck` | دالة |
| `يو_في_لوب_لوب_UV_تيمير` | `uvloop.loop.UVTimer` | دالة |
| `يو_في_لوب_لوب_UV_ريكويست` | `uvloop.loop.UVRequest` | دالة |
| `يو_في_لوب_لوب_UV_سوكيت_هاندل` | `uvloop.loop.UVSocketHandle` | دالة |
| `يو_في_لوب_لوب_UV_هاندل` | `uvloop.loop.UVHandle` | دالة |
| `يو_في_لوب_لوب_UV_يدل` | `uvloop.loop.UVIdle` | دالة |
| `يو_في_لوب_لوب_ادر_معلومات` | `uvloop.loop.AddrInfo` | دالة |
| `يو_في_لوب_لوب_ادر_معلومات_ريكويست` | `uvloop.loop.AddrInfoRequest` | دالة |
| `يو_في_لوب_لوب_اسم_معلومات_ريكويست` | `uvloop.loop.NameInfoRequest` | دالة |
| `يو_في_لوب_لوب_اقرأ_سوبروسيس_بيب_بروتو` | `uvloop.loop.ReadSubprocessPipeProto` | دالة |
| `يو_في_لوب_لوب_اقرأ_سوبروسيس_بيب_بروتو_بيانات_ريسيفيد` | `uvloop.loop.ReadSubprocessPipeProto.data_received` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت` | `uvloop.loop.ReadUnixTransport` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_ابورت` | `uvloop.loop.ReadUnixTransport.abort` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_اكتب` | `uvloop.loop.ReadUnixTransport.write` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_اكتب_يوف` | `uvloop.loop.ReadUnixTransport.write_eof` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_جلب_اكتب_بوفير_حجم` | `uvloop.loop.ReadUnixTransport.get_write_buffer_size` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_جلب_اكتب_بوفير_ليميتس` | `uvloop.loop.ReadUnixTransport.get_write_buffer_limits` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_ضبط_اكتب_بوفير_ليميتس` | `uvloop.loop.ReadUnixTransport.set_write_buffer_limits` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_كان_اكتب_يوف` | `uvloop.loop.ReadUnixTransport.can_write_eof` | دالة |
| `يو_في_لوب_لوب_اقرأ_ونيكس_ترانسبورت_وريتيلينيس` | `uvloop.loop.ReadUnixTransport.writelines` | دالة |
| `يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو` | `uvloop.loop.WriteSubprocessPipeProto` | دالة |
| `يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_باوس_وريتينج` | `uvloop.loop.WriteSubprocessPipeProto.pause_writing` | دالة |
| `يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_ريسوم_وريتينج` | `uvloop.loop.WriteSubprocessPipeProto.resume_writing` | دالة |
| `يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_كونيكتيون_لوست` | `uvloop.loop.WriteSubprocessPipeProto.connection_lost` | دالة |
| `يو_في_لوب_لوب_اكتب_سوبروسيس_بيب_بروتو_كونيكتيون_ماد` | `uvloop.loop.WriteSubprocessPipeProto.connection_made` | دالة |
| `يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت` | `uvloop.loop.WriteUnixTransport` | دالة |
| `يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت_باوس_ريدينج` | `uvloop.loop.WriteUnixTransport.pause_reading` | دالة |
| `يو_في_لوب_لوب_اكتب_ونيكس_ترانسبورت_ريسوم_ريدينج` | `uvloop.loop.WriteUnixTransport.resume_reading` | دالة |
| `يو_في_لوب_لوب_الأقل_حديثاً_ذاكرة_مؤقتة` | `uvloop.loop.LruCache` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت` | `uvloop.loop.PseudoSocket` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_أغلق` | `uvloop.loop.PseudoSocket.close` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_اكسيبت` | `uvloop.loop.PseudoSocket.accept` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_بيند` | `uvloop.loop.PseudoSocket.bind` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_جلب_ينهيريتابل` | `uvloop.loop.PseudoSocket.get_inheritable` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_جيتبيرنام` | `uvloop.loop.PseudoSocket.getpeername` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_جيتسوكنام` | `uvloop.loop.PseudoSocket.getsockname` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_جيتسوكوبت` | `uvloop.loop.PseudoSocket.getsockopt` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_جيتيمياوت` | `uvloop.loop.PseudoSocket.gettimeout` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_دوب` | `uvloop.loop.PseudoSocket.dup` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ديتاتش` | `uvloop.loop.PseudoSocket.detach` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكف` | `uvloop.loop.PseudoSocket.recv` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكف_ينتو` | `uvloop.loop.PseudoSocket.recv_into` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكفروم` | `uvloop.loop.PseudoSocket.recvfrom` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكفروم_ينتو` | `uvloop.loop.PseudoSocket.recvfrom_into` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكفمسج` | `uvloop.loop.PseudoSocket.recvmsg` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ريكفمسج_ينتو` | `uvloop.loop.PseudoSocket.recvmsg_into` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيتبلوكينج` | `uvloop.loop.PseudoSocket.setblocking` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيتسوكوبت` | `uvloop.loop.PseudoSocket.setsockopt` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيتيمياوت` | `uvloop.loop.PseudoSocket.settimeout` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيند` | `uvloop.loop.PseudoSocket.send` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيندال` | `uvloop.loop.PseudoSocket.sendall` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيندتو` | `uvloop.loop.PseudoSocket.sendto` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيندفيل` | `uvloop.loop.PseudoSocket.sendfile` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيندمسج` | `uvloop.loop.PseudoSocket.sendmsg` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_سيندمسج_افالج` | `uvloop.loop.PseudoSocket.sendmsg_afalg` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_شار` | `uvloop.loop.PseudoSocket.share` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_شوتدون` | `uvloop.loop.PseudoSocket.shutdown` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ضبط_ينهيريتابل` | `uvloop.loop.PseudoSocket.set_inheritable` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_فيلينو` | `uvloop.loop.PseudoSocket.fileno` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_كونيكت` | `uvloop.loop.PseudoSocket.connect` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_كونيكت_يكس` | `uvloop.loop.PseudoSocket.connect_ex` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ليستين` | `uvloop.loop.PseudoSocket.listen` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_ماكيفيل` | `uvloop.loop.PseudoSocket.makefile` | دالة |
| `يو_في_لوب_لوب_بسيودو_سوكيت_يوكتل` | `uvloop.loop.PseudoSocket.ioctl` | دالة |
| `يو_في_لوب_لوب_تيمير_هاندل` | `uvloop.loop.TimerHandle` | دالة |
| `يو_في_لوب_لوب_تيمير_هاندل_كانسيل` | `uvloop.loop.TimerHandle.cancel` | دالة |
| `يو_في_لوب_لوب_تيمير_هاندل_كانسيليد` | `uvloop.loop.TimerHandle.cancelled` | دالة |
| `يو_في_لوب_لوب_تيمير_هاندل_وهين` | `uvloop.loop.TimerHandle.when` | دالة |
| `يو_في_لوب_لوب_سوك_ادر_هولدير` | `uvloop.loop.SockAddrHolder` | دالة |
| `يو_في_لوب_لوب_سيرفير` | `uvloop.loop.Server` | دالة |
| `يو_في_لوب_لوب_سيرفير_أغلق` | `uvloop.loop.Server.close` | دالة |
| `يو_في_لوب_لوب_سيرفير_انتظار_كلوسيد` | `uvloop.loop.Server.wait_closed` | دالة |
| `يو_في_لوب_لوب_سيرفير_بدء_سيرفينج` | `uvloop.loop.Server.start_serving` | دالة |
| `يو_في_لوب_لوب_سيرفير_جلب_لوب` | `uvloop.loop.Server.get_loop` | دالة |
| `يو_في_لوب_لوب_سيرفير_سيرف_فوريفير` | `uvloop.loop.Server.serve_forever` | دالة |
| `يو_في_لوب_لوب_سيرفير_هل_سيرفينج` | `uvloop.loop.Server.is_serving` | دالة |
| `يو_في_لوب_لوب_لوب` | `uvloop.loop.Loop` | دالة |
| `يو_في_لوب_لوب_لوب_أضف_ريدير` | `uvloop.loop.Loop.add_reader` | دالة |
| `يو_في_لوب_لوب_لوب_أضف_سيجنال_هاندلير` | `uvloop.loop.Loop.add_signal_handler` | دالة |
| `يو_في_لوب_لوب_لوب_أضف_وريتير` | `uvloop.loop.Loop.add_writer` | دالة |
| `يو_في_لوب_لوب_لوب_أغلق` | `uvloop.loop.Loop.close` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_تاسك` | `uvloop.loop.Loop.create_task` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_داتاجرام_يندبوينت` | `uvloop.loop.Loop.create_datagram_endpoint` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_سيرفير` | `uvloop.loop.Loop.create_server` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_فوتور` | `uvloop.loop.Loop.create_future` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_كونيكتيون` | `uvloop.loop.Loop.create_connection` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_ونيكس_سيرفير` | `uvloop.loop.Loop.create_unix_server` | دالة |
| `يو_في_لوب_لوب_لوب_إنشاء_ونيكس_كونيكتيون` | `uvloop.loop.Loop.create_unix_connection` | دالة |
| `يو_في_لوب_لوب_لوب_إيقاف` | `uvloop.loop.Loop.stop` | دالة |
| `يو_في_لوب_لوب_لوب_احذف_ريدير` | `uvloop.loop.Loop.remove_reader` | دالة |
| `يو_في_لوب_لوب_لوب_احذف_سيجنال_هاندلير` | `uvloop.loop.Loop.remove_signal_handler` | دالة |
| `يو_في_لوب_لوب_لوب_احذف_وريتير` | `uvloop.loop.Loop.remove_writer` | دالة |
| `يو_في_لوب_لوب_لوب_استدعاء_استثناء_هاندلير` | `uvloop.loop.Loop.call_exception_handler` | دالة |
| `يو_في_لوب_لوب_لوب_استدعاء_سون` | `uvloop.loop.Loop.call_soon` | دالة |
| `يو_في_لوب_لوب_لوب_استدعاء_سون_ثريدساف` | `uvloop.loop.Loop.call_soon_threadsafe` | دالة |
| `يو_في_لوب_لوب_لوب_استدعاء_عند` | `uvloop.loop.Loop.call_at` | دالة |
| `يو_في_لوب_لوب_لوب_استدعاء_لاتير` | `uvloop.loop.Loop.call_later` | دالة |
| `يو_في_لوب_لوب_لوب_افتراضي_استثناء_هاندلير` | `uvloop.loop.Loop.default_exception_handler` | دالة |
| `يو_في_لوب_لوب_لوب_بدء_تلس` | `uvloop.loop.Loop.start_tls` | دالة |
| `يو_في_لوب_لوب_لوب_جلب_استثناء_هاندلير` | `uvloop.loop.Loop.get_exception_handler` | دالة |
| `يو_في_لوب_لوب_لوب_جلب_تاسك_فاكتوري` | `uvloop.loop.Loop.get_task_factory` | دالة |
| `يو_في_لوب_لوب_لوب_جلب_ديبوج` | `uvloop.loop.Loop.get_debug` | دالة |
| `يو_في_لوب_لوب_لوب_جيتادرينفو` | `uvloop.loop.Loop.getaddrinfo` | دالة |
| `يو_في_لوب_لوب_لوب_جيتنامينفو` | `uvloop.loop.Loop.getnameinfo` | دالة |
| `يو_في_لوب_لوب_لوب_سوبروسيس_شيل` | `uvloop.loop.Loop.subprocess_shell` | دالة |
| `يو_في_لوب_لوب_لوب_سوبروسيس_يكسيك` | `uvloop.loop.Loop.subprocess_exec` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_اكسيبت` | `uvloop.loop.Loop.sock_accept` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_ريكف` | `uvloop.loop.Loop.sock_recv` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_ريكف_ينتو` | `uvloop.loop.Loop.sock_recv_into` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_ريكفروم` | `uvloop.loop.Loop.sock_recvfrom` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_ريكفروم_ينتو` | `uvloop.loop.Loop.sock_recvfrom_into` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_سيندال` | `uvloop.loop.Loop.sock_sendall` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_سيندتو` | `uvloop.loop.Loop.sock_sendto` | دالة |
| `يو_في_لوب_لوب_لوب_سوك_كونيكت` | `uvloop.loop.Loop.sock_connect` | دالة |
| `يو_في_لوب_لوب_لوب_شغّل_فوريفير` | `uvloop.loop.Loop.run_forever` | دالة |
| `يو_في_لوب_لوب_لوب_شغّل_ونتيل_كومبليت` | `uvloop.loop.Loop.run_until_complete` | دالة |
| `يو_في_لوب_لوب_لوب_شغّل_ين_يكسيكوتور` | `uvloop.loop.Loop.run_in_executor` | دالة |
| `يو_في_لوب_لوب_لوب_شوتدون_اسينكجينس` | `uvloop.loop.Loop.shutdown_asyncgens` | دالة |
| `يو_في_لوب_لوب_لوب_شوتدون_افتراضي_يكسيكوتور` | `uvloop.loop.Loop.shutdown_default_executor` | دالة |
| `يو_في_لوب_لوب_لوب_ضبط_استثناء_هاندلير` | `uvloop.loop.Loop.set_exception_handler` | دالة |
| `يو_في_لوب_لوب_لوب_ضبط_افتراضي_يكسيكوتور` | `uvloop.loop.Loop.set_default_executor` | دالة |
| `يو_في_لوب_لوب_لوب_ضبط_تاسك_فاكتوري` | `uvloop.loop.Loop.set_task_factory` | دالة |
| `يو_في_لوب_لوب_لوب_ضبط_ديبوج` | `uvloop.loop.Loop.set_debug` | دالة |
| `يو_في_لوب_لوب_لوب_كونيكت_اقرأ_بيب` | `uvloop.loop.Loop.connect_read_pipe` | دالة |
| `يو_في_لوب_لوب_لوب_كونيكت_اكتب_بيب` | `uvloop.loop.Loop.connect_write_pipe` | دالة |
| `يو_في_لوب_لوب_لوب_كونيكت_اكسيبتيد_سوكيت` | `uvloop.loop.Loop.connect_accepted_socket` | دالة |
| `يو_في_لوب_لوب_لوب_هل_رونينج` | `uvloop.loop.Loop.is_running` | دالة |
| `يو_في_لوب_لوب_لوب_هل_كلوسيد` | `uvloop.loop.Loop.is_closed` | دالة |
| `يو_في_لوب_لوب_لوب_وقت` | `uvloop.loop.Loop.time` | دالة |
| `يو_في_لوب_لوب_ملف_سيستيم_يفينت` | `uvloop.loop.FileSystemEvent` | دالة |
| `يو_في_لوب_لوب_هاندل` | `uvloop.loop.Handle` | دالة |
| `يو_في_لوب_لوب_هاندل_كانسيل` | `uvloop.loop.Handle.cancel` | دالة |
| `يو_في_لوب_لوب_هاندل_كانسيليد` | `uvloop.loop.Handle.cancelled` | دالة |
| `يو_في_لوب_لوب_ونيكس_ترانسبورت` | `uvloop.loop.UnixTransport` | دالة |
| `يو_في_لوب_لوب_ونيكس_سيرفير` | `uvloop.loop.UnixServer` | دالة |
| `يو_في_لوب_لوب_ملف_سيستيم_يفينت_تشانج` | `uvloop.loop.FileSystemEvent.CHANGE` | ثابت |
| `يو_في_لوب_لوب_ملف_سيستيم_يفينت_رينام` | `uvloop.loop.FileSystemEvent.RENAME` | ثابت |
| `يو_في_لوب_لوب_ملف_سيستيم_يفينت_رينام_تشانج` | `uvloop.loop.FileSystemEvent.RENAME_CHANGE` | ثابت |
