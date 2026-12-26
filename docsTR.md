# Nasıl çalışıyor bu?
- sudo stealer poc çalışma mantığı oldukça basitir. 
- tüm work flow açıklamamız gerekirse
> -  `main.py` dosyası çalışır
> -  `fishscript.fish` ve `.payload.py` dosyaları oluşturulur
- bundan sonrası hedefinize kalmıştır
> -  sudo yazıldığı anda fishscript.fish .payload.py çalıştırır
> -  payload.py sudo yu taklit ederek alır (sudodan ayırmanın tek farkı şifrenizin gözükmesidir.)
> -  pass .pass.txt ye kayıt edilir.


