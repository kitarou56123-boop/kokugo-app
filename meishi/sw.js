// 名刺アプリは https://kitarou56123-boop.github.io/meishi/ に引っ越した。古い仕組みは自分で外れる
self.addEventListener("install", e => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil(self.registration.unregister()));
