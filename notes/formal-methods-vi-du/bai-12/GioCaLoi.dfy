// Bài 12: bản lỗi của bài 1. Dafny từ chối mà không cần chạy test nào.
method SoGioCa(batDau: int, ketThuc: int) returns (soGio: int)
  requires 0 <= batDau <= 23 && 0 <= ketThuc <= 23
  ensures 0 <= soGio <= 23
  ensures (batDau + soGio) % 24 == ketThuc
{
  if ketThuc >= batDau {
    soGio := ketThuc - batDau;
  } else {
    soGio := batDau - ketThuc;      // chính là abs
  }
}
