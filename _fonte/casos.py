"""Casos de antes e depois por página de procedimento.

Cada item: (arquivo-base em assets/img/casos, legenda, proporção, rótulo 1, rótulo 2, (largura, altura) da 1ª foto, (largura, altura) da 2ª).
O primeiro caso de cada página também aparece no topo dela e nos artigos relacionados.
Fotos enviadas pelo Dr. Thiago em 19/12/2026, recortadas no tamanho original, sem rosto."""

CASOS = {
    "protese-de-mama": [
        ("protese-de-mama-01", "Prótese de Mama Recuperação Rápida TD", "1/1", "Antes", "Depois", (536, 536), (514, 514)),
        ("protese-de-mama-02", "Prótese de Mama Recuperação Rápida TD", "1/1", "Antes", "Depois", (478, 478), (450, 450)),
        ("protese-de-mama-03", "Prótese de Mama Recuperação Rápida TD", "1/1", "Antes", "Depois", (470, 470), (393, 393)),
    ],
    "mastopexia-com-protese": [
        ("mastopexia-com-protese-01", "Mastopexia com prótese", "1/1", "Antes", "Depois", (599, 599), (378, 378)),
        ("mastopexia-com-protese-02", "Mastopexia com prótese", "1/1", "Antes", "Depois", (485, 485), (582, 582)),
        ("mastopexia-com-protese-03", "Mastopexia com prótese", "4/3", "Antes", "Depois", (630, 472), (418, 313)),
        ("mastopexia-com-protese-04", "Mastopexia com prótese", "1/1", "Antes", "Depois", (479, 479), (394, 393)),
        ("mastopexia-com-protese-05", "Mastopexia com prótese", "1/1", "Antes", "Depois", (390, 391), (357, 357)),
        ("mastopexia-com-protese-06", "Mastopexia com prótese e MiniLipoLaserTD no abdome", "3/4", "Antes", "Depois", (273, 364), (287, 382)),
    ],
    "minilipolaser": [
        ("minilipolaser-01", "MiniLipoLaserTD no abdome", "1/1", "Antes", "Depois", (485, 485), (487, 487)),
        ("minilipolaser-02", "MiniLipoLaserTD no abdome e nos flancos", "1/1", "Antes", "Depois", (455, 455), (425, 426)),
        ("minilipolaser-03", "MiniLipoLaserTD no abdome e nos flancos", "1/1", "Antes", "Depois", (636, 635), (546, 546)),
        ("minilipolaser-04", "MiniLipoLaserTD no abdome", "3/4", "Antes", "Depois", (330, 440), (470, 627)),
        ("minilipolaser-05", "MiniLipoLaserTD nas costas e nos flancos", "1/1", "Antes", "Depois", (433, 433), (460, 460)),
        ("minilipolaser-06", "MiniLipoLaserTD nos braços", "4/3", "Antes", "Depois", (603, 452), (447, 335)),
        ("minilipolaser-07", "MiniLipoLaserTD nos braços", "4/5", "Antes", "Depois", (250, 313), (420, 525)),
        ("minilipolaser-08", "MiniLipoLaserTD no culote", "1/1", "Antes", "Depois", (454, 454), (454, 454)),
        ("minilipolaser-09", "MiniLipoLaserTD no culote", "1/1", "Antes", "Depois", (382, 383), (373, 374)),
        ("minilipolaser-10", "MiniLipoLaserTD nos flancos", "3/4", "Pós-operatório", "Depois", (600, 800), (512, 683)),
        ("minilipolaser-11", "MiniLipoLaserTD na lateral da mama", "16/9", "Antes", "Depois", (553, 311), (616, 347)),
        ("minilipolaser-12", "MiniLipoLaserTD no abdome, paciente homem", "1/1", "Antes", "Depois", (520, 520), (376, 376)),
        ("minilipolaser-13", "MiniLipoLaserTD nas costas e nos flancos, paciente homem", "4/3", "Antes", "Depois", (687, 515), (800, 600)),
    ],
    "lipoabdominoplastia": [
        ("lipoabdominoplastia-01", "Lipoabdominoplastia", "4/5", "Antes", "Depois", (409, 512), (355, 443)),
        ("lipoabdominoplastia-02", "Lipoabdominoplastia, a mesma paciente em outro momento", "1/1", "Antes", "Depois", (433, 433), (433, 433)),
        ("lipoabdominoplastia-03", "Lipoabdominoplastia", "1/1", "Antes", "Depois", (368, 368), (435, 435)),
        ("lipoabdominoplastia-04", "Lipoabdominoplastia", "1/1", "Antes", "Depois", (455, 455), (520, 520)),
    ],
    "enxerto-gluteo": [
        ("enxerto-gluteo-01", "Enxerto glúteo com MiniLipoLaserTD nos flancos", "3/4", "Antes", "Depois", (318, 424), (327, 436)),
        ("enxerto-gluteo-02", "Enxerto glúteo com MiniLipoLaserTD no culote, pós-operatório recente", "1/1", "Antes", "Depois", (657, 657), (419, 419)),
    ],
}
