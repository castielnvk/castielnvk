import sys; sys.path.append('/workspace/castielnvk/kadr-xarici/template')
from render import *
import cover as C
o = cv2.imread('src/old1920.jpg')[..., ::-1].astype(np.float32) / 255.
C.cover(C.fit(grade(o, 'sep') * 1.1, 1000, .5, .30, 1.0), C.fit(grade(raw('a1', 1.6), 'ai') * 1.25, 1000, .5, .40, 1.0), 'BAKININ MƏRKƏZİNDƏ', 'SƏADƏT SARAYI', 'NƏ GİZLƏDİR?', 'Bakı, 1920', 'cover_n.jpg', 'fonts')
