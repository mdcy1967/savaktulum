from layout import sayfa_olustur


def tum_sayfalari_getir() -> dict[str, str]:
    ana_icerik = """
    <h2>Şavak Aşireti Hakkında</h2>
    <img src="img/cadir.jpg" alt="Yaylada Türkmen Çadırı" class="sayfa-gorsel">
    <p>
        Şavak Aşireti, Doğu Anadolu'da Elazığ, Çemişgezek, Pertek de yaşayan, köklü göçer ve yarı-göçer kültürüyle tanınan bir topluluktur. Yüzyıllardır doğayla iç içe sürdürülen hayvancılık ve yaylacılık geleneği, aşiretin yaşam biçimini, mutfağını ve el sanatlarını şekillendirmiştir.
    </p>
    <p>
    Bahar aylarında sürüleriyle birlikte yüksek rakımlı ve zengin bitki örtüsüne sahip yaylalara göç eden Şavaklar, sonbahara kadar bu yaylalarda kalarak geleneksel üretim yöntemlerini yaşatmaya devam ederler.
    </p>
    <p>
    Şavak Aşireti, 24 Oğuz Boyundan Bayat Boyuna mensupturlar. Şavak Koyunu olarak bilinen aşiretin kendi koyun ırkı Karaman Koyunundan gelmektedir. Karaman Koyunu orta asyadan göçebe Türkmenler ile beraber Anadoluya gelmiştir. Şavak Koyunu ise bu koyun ailesine mensuptur. soğu seven, otunu seçen, temiz sudan içen, sütlük bir koyundur.
    </p>
    <h3>Kültürel Mirasımız</h3>
    <div class="kartlar">
        <div class="kart">
            <h3>Şavak Tulum Peyniri</h3>
            <p>Yüksek yaylaların doğal sütünden, geleneksel yöntemlerle hazırlanan peynir.</p>
            <a href="peynir.html" class="buton">İncele</a>
        </div>
        <div class="kart">
            <h3>Şavak Kilimi</h3>
            <p>Doğal yün ve kök boyalarla dokunan, motifleri anlam taşıyan el sanatı.</p>
            <a href="kilim.html" class="buton">İncele</a>
        </div>
    </div>
    """

    peynir_icerik = """
    <h2>Şavak Tulum Peyniri</h2>
    <img src="img/peynir.jpg" alt="Şavak Tulum Peyniri" class="sayfa-gorsel">
    <p>
        Şavak Tulum Peyniri, Doğu Anadolu'nun yüksek rakımlı yaylalarında doğal bitki örtüsüyle beslenen koyun ve keçilerin sütünden elde edilen, katkısız ve geleneksel yöntemlerle hazırlanan dünyaca ünlü bir peynir çeşididir. Kendine has yoğun aroması, doğal rengi ve ufalanan yapısıyla sofraların vazgeçilmezidir.
    </p>
    <h3>Üretim Aşamaları</h3>
    <ul>
        <li><strong>Sağım ve Süzme:</strong> Yaylalarda sağılan taze koyun sütleri temiz bezlerden süzülerek hazırlanır.</li>
        <li><strong>Mayalama:</strong> Süt, doğal şirden mayası kullanılarak uygun sıcaklıkta mayalanır ve pıhtılaşması beklenir.</li>
        <li><strong>Süzme ve Parçalama:</strong>Oluşan teleme (peynir pıhtısı) bez torbalara alınarak suyu iyice süzülür ve küçük parçalara ayrılır.</li>
        <li><strong>Tuzlama ve Basım:</strong> Kaya tuzu ile harmanlanan peynir, temizlenmiş deri tulumlara veya özel bidonlara hava almayacak şekilde sıkıca basılır.</li>
        <li><strong>Olgunlaştırma:</strong> Soğuk hava depolarında aylarca bekletilerek eşsiz lezzetine ve kıvamına ulaşması sağlanır.</li>
    </ul>
    <h3>Neden Özeldir?</h3>
    <p>
    Hiçbir katkı maddesi içermemesi ve hayvanların tamamen serbest dolaşarak kekik, geven ve dağ çiçekleri gibi yüzlerce endemik bitkiyle beslenmesi, Şavak Tulum Peyniri'ni diğer peynirlerden ayıran en önemli özelliktir. Ayrıca protein ve kalsiyum açısından oldukça zengin bir besin kaynağıdır.
    </p>
    <a href="index.html" class="buton">&larr; Ana Sayfaya Dön</a>
    """

    kilim_icerik = """
    <h2>Şavak Kilimi</h2>
    <img src="img/kilim.jpg" alt="Şavak Kilimi" class="sayfa-gorsel">
    <p>
        Şavak Kilimi, aşiretin yüzyıllardır süregelen göçer yaşam kültürünü, duygularını ve doğa sevgisini ilmek ilmek yansıtan geleneksel bir el sanatıdır. Tamamen el emeği ile dokunan bu kilimler, sağlam yapısı ve canlı renkleriyle Anadolu dokuma kültürünün en özel örnekleri arasında yer alır.
    </p>
    <h3>Temel Özellikler</h3>
    <ul>
        <li><strong>Doğal İplik:</strong> Yaylalarda yetiştirilen koyunlardan elde edilen saf yünler kırkılıp temizlendikten sonra eğrilerek iplik haline getirilir.</li>
        <li><strong>Kök Boya:</strong>  İplikler kimyasal madde kullanılmadan ceviz kabuğu, soğan zarı, papatya ve çeşitli dağ bitkilerinden elde edilen doğal boyalarla renklendirilir.</li>
        <li><strong>Motif Dili:</strong>  Kilimlerdeki her bir geometrik desen ayrı bir anlam taşır; koçboynuzu (güç ve yiğitlik), elibelinde (bereket ve annelik), muska ve göz motifleri (nazar ve korunma) en sık kullanılan figürlerdir. </li>
        <li><strong>Canlı Renk Uyumu:</strong> Genellikle kiremit kırmızısı, koyu lacivert, toprak kahvesi, hardal sarısı ve krem tonları bir arada kullanılarak güçlü bir kontrast oluşturulur. </li>
    </ul>
    <h3>Kültürel Önemi</h3>
    <p>
    Geleneksel olarak genç kızların çeyizlerinin vazgeçilmez bir parçası olan Şavak kilimleri, aynı zamanda yayla çadırlarının tabanını süsleyerek soğuğa karşı yalıtım sağlamıştır. Günümüzde de hem ev dekorasyonunda hem de kültürel bir miras olarak büyük değer görmektedir.
    </p>
    <a href="index.html" class="buton">&larr; Ana Sayfaya Dön</a>
    """

    return {
        "index.html": sayfa_olustur("Şavak Aşireti - Ana Sayfa", "index.html", ana_icerik),
        "peynir.html": sayfa_olustur("Şavak Tulum Peyniri", "peynir.html", peynir_icerik),
        "kilim.html": sayfa_olustur("Şavak Kilimi", "kilim.html", kilim_icerik),
    }