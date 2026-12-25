class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        if len(B) > len(A):
            A, B = B, A

        total_len = len(A) + len(B)
        half_len = total_len // 2
        l, r = 0, len(B) - 1

        while True:
            m = (l + r) // 2
            other = half_len - m - 2

            A_right = A[other + 1] if other + 1 < len(A) else float('infinity')
            A_left =  A[other] if other >= 0 else float('-infinity')
            B_right = B[m + 1] if m + 1 < len(B) else float('infinity')
            B_left = B[m] if m >= 0 else float('-infinity')

            if A_right >= B_left and B_right >= A_left:
                if total_len % 2 == 1:
                    return min(B_right, A_right)
                else:
                    return (max(A_left, B_left) + min(B_right, A_right)) / 2
            elif A_right < B_left:
                r = m - 1
            else:
                l = m + 1
            