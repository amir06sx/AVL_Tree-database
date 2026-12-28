from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Optional, Tuple


@dataclass
class AVLNode:
    key: Any
    value: Any
    left: Optional[AVLNode] = None
    right: Optional[AVLNode] = None
    height: int = 1


class AVLTree:
    def __init__(self) -> None:
        self.root: Optional[AVLNode] = None

    @staticmethod
    def _height(node: Optional[AVLNode]) -> int:
        return node.height if node else 0

    @classmethod
    def _balance_factor(cls, node: Optional[AVLNode]) -> int:
        if not node:
            return 0
        return cls._height(node.left) - cls._height(node.right)

    @classmethod
    def _update_height(cls, node: AVLNode) -> None:
        node.height = 1 + max(cls._height(node.left), cls._height(node.right))

    @classmethod
    def _rotate_right(cls, y: AVLNode) -> AVLNode:
        x = y.left
        assert x is not None
        t2 = x.right

        # دوران به راست
        x.right = y
        y.left = t2

        # به‌روزرسانی ارتفاع‌ها (ابتدا فرزند، سپس والد جدید)
        cls._update_height(y)
        cls._update_height(x)
        return x

    @classmethod
    def _rotate_left(cls, x: AVLNode) -> AVLNode:
        y = x.right
        assert y is not None
        t2 = y.left

        # دوران به چپ
        y.left = x
        x.right = t2

        # به‌روزرسانی ارتفاع‌ها
        cls._update_height(x)
        cls._update_height(y)
        return y

    @staticmethod
    def _min_value_node(node: AVLNode) -> AVLNode:
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    def delete(self, key: Any) -> bool:
        """حذف کلید از درخت. اگر کلید وجود داشت True و در غیر این صورت False برمی‌گرداند."""
        self.root, deleted = self._delete(self.root, key)
        return deleted

    def _delete(self, node: Optional[AVLNode], key: Any) -> Tuple[Optional[AVLNode], bool]:
        if node is None:
            return None, False

        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
            if not deleted:
                return node, False
        elif key > node.key:
            node.right, deleted = self._delete(node.right, key)
            if not deleted:
                return node, False
        else:
            # گره پیدا شد
            # حالت ۱ و ۲: برگ یا تک‌فرزند
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True

            # حالت ۳: دوفرزند -> جایگزینی با کوچک‌ترین گره زیردرخت راست
            successor = self._min_value_node(node.right)
            node.key = successor.key
            node.value = successor.value
            node.right, _ = self._delete(node.right, successor.key)
            deleted = True

        # به‌روزرسانی ارتفاع گره فعلی
        self._update_height(node)

        # بررسی ضریب توازن و اعمال دوران‌های لازم
        balance = self._balance_factor(node)

        # LL
        if balance > 1 and self._balance_factor(node.left) >= 0:
            return self._rotate_right(node), True

        # LR
        if balance > 1 and self._balance_factor(node.left) < 0:
            assert node.left is not None
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node), True

        # RR
        if balance < -1 and self._balance_factor(node.right) <= 0:
            return self._rotate_left(node), True

        # RL
        if balance < -1 and self._balance_factor(node.right) > 0:
            assert node.right is not None
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node), True

        return node, True

    def validate(self) -> Tuple[bool, str]:
        """بررسی شرط BST، صحت ارتفاع‌ها و توازن AVL در کل درخت."""
        def _check(node: Optional[AVLNode], low: Any, high: Any) -> Tuple[bool, int, str]:
            if node is None:
                return True, 0, ""

            if low is not None and not (node.key > low):
                return False, 0, f"BST violation at {node.key} (<= {low})"
            if high is not None and not (node.key < high):
                return False, 0, f"BST violation at {node.key} (>= {high})"

            ok_l, h_l, err_l = _check(node.left, low, node.key)
            if not ok_l:
                return False, 0, err_l

            ok_r, h_r, err_r = _check(node.right, node.key, high)
            if not ok_r:
                return False, 0, err_r

            expected_h = 1 + max(h_l, h_r)
            if node.height != expected_h:
                return False, 0, f"Height mismatch at {node.key}: got {node.height}, expected {expected_h}"

            bf = h_l - h_r
            if abs(bf) > 1:
                return False, 0, f"Balance violation at {node.key}: bf={bf}"

            return True, expected_h, ""

        ok, _, msg = _check(self.root, None, None)
        return (True, "OK (order, balance, heights)") if ok else (False, msg)

eof
cat << 'EOF' > .gitignore
__pycache__/
*.py[cod]
.venv/
