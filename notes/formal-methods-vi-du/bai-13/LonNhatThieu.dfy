// Bài 13: cùng code, nhưng bỏ hết loop invariant. Dafny không chứng minh được nữa.
method LonNhat(a: array<int>) returns (m: int)
  requires a.Length > 0
  ensures forall k :: 0 <= k < a.Length ==> a[k] <= m     // không số nào lớn hơn m
  ensures exists k :: 0 <= k < a.Length && a[k] == m      // và m có trong mảng
{
  m := a[0];
  var i := 1;
  while i < a.Length
  {
    if a[i] > m {
      m := a[i];
    }
    i := i + 1;
  }
}
