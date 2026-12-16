import cv2, numpy as np
ref = cv2.imread('ref.png')
poly = np.array([(900, 380), (1048, 380), (1048, 1660), (705, 1660), (690, 1460), (690, 1270), (735, 1235),
                 (740, 1040), (765, 950), (785, 850), (825, 715), (875, 580)], np.int32)
rm = np.zeros((ref.shape[0], ref.shape[1] + 100), np.uint8); cv2.fillPoly(rm, [poly], 255)
# extend ref down by 40 px (replicate) so the bottom of the frame is covered
ref = cv2.copyMakeBorder(ref, 0, 0, 0, 100, cv2.BORDER_REFLECT); ref = cv2.copyMakeBorder(ref, 0, 40, 0, 0, cv2.BORDER_REPLICATE)
rm = cv2.copyMakeBorder(rm, 0, 40, 0, 0, cv2.BORDER_REPLICATE)
for k in range(8):
    A = np.load('sm/A%d.npy' % k)
    t = cv2.warpAffine(ref, A, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.warpAffine(rm, A, (1080, 1920), flags=cv2.INTER_LINEAR)
    m = cv2.GaussianBlur(m, (31, 31), 0)
    cv2.imwrite('sm/tree%d.png' % k, t); cv2.imwrite('sm/treem%d.png' % k, m)
