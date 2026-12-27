// Bài 13: tìm số lớn nhất trong mảng.
method LonNhat(a: array<int>) returns (m: int)
  requires a.Length > 0
  ensures forall k :: 0 <= k < a.Length ==> a[k] <= m     // không số nào lớn hơn m
  ensures exists k :: 0 <= k < a.Length && a[k] == m      // và m có trong mảng
{
  m := a[0];
  var i := 1;
  while i < a.Length
    invariant 1 <= i <= a.Length
    invariant forall k :: 0 <= k < i ==> a[k] <= m        // đúng với phần đã xem
    invariant exists k :: 0 <= k < i && a[k] == m
  {
    if a[i] > m {
      m := a[i];
    }
    i := i + 1;
  }
}
