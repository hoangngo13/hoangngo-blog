// Bài 12: hàm giờ ca làm của bài 1, lần này spec nằm ngay trong hàm.
method SoGioCa(batDau: int, ketThuc: int) returns (soGio: int)
  requires 0 <= batDau <= 23 && 0 <= ketThuc <= 23    // precondition
  ensures 0 <= soGio <= 23                            // postcondition
  ensures (batDau + soGio) % 24 == ketThuc
{
  soGio := (ketThuc - batDau) % 24;
}

// Nơi gọi hàm chỉ biết những gì ensures nói, và Dafny vẫn suy ra được 8.
method Goi() {
  var gio := SoGioCa(22, 6);
  assert gio == 8;
}
