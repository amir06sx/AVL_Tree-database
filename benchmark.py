import random
import time
import math
import csv

# کلاس درخت AVL را از فایل اصلی پروژه وارد می‌کنیم.
# به این ترتیب از پیاده‌سازی هم‌گروهی‌ها استفاده می‌کنیم
# و نیازی به تغییر فایل kelidban.py نداریم.
from kelidban import AvlTree


# تعداد کلیدهایی که در هر آزمایش درج می‌شوند.
N = 100_000

# تعیین Seed باعث می‌شود داده‌های تصادفی در اجراهای مختلف
# یکسان باشند و نتایج قابل مقایسه شوند.
RANDOM_SEED = 42


# --------------------------------------------------
# پیاده‌سازی یک گره برای درخت جست‌وجوی دودویی ساده
# --------------------------------------------------

class SimpleBSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


# --------------------------------------------------
# پیاده‌سازی درخت جست‌وجوی دودویی معمولی (BST)
# --------------------------------------------------

class SimpleBST:
    def __init__(self):
        # در ابتدا درخت خالی است.
        self.root = None

        # تعداد گره‌های موجود در درخت
        self.size = 0

    def insert(self, key, value):
        # گره جدیدی با کلید و مقدار موردنظر ایجاد می‌کنیم.
        new_node = SimpleBSTNode(key, value)

        # اگر درخت خالی باشد، گره جدید ریشه می‌شود.
        if self.root is None:
            self.root = new_node
            self.size += 1
            return

        # از ریشه شروع می‌کنیم و محل مناسب درج را پیدا می‌کنیم.
        current = self.root

        # از حلقه استفاده می‌کنیم تا برای درخت نامتعادل
        # و زنجیره‌ای با عمق زیاد، خطای Recursion رخ ندهد.
        while True:

            # اگر کلید جدید کوچک‌تر باشد، به سمت چپ می‌رویم.
            if key < current.key:

                # اگر فرزند چپ خالی باشد، گره جدید را آنجا قرار می‌دهیم.
                if current.left is None:
                    current.left = new_node
                    self.size += 1
                    return

                # در غیر این صورت بررسی را از فرزند چپ ادامه می‌دهیم.
                current = current.left

            # اگر کلید جدید بزرگ‌تر باشد، به سمت راست می‌رویم.
            elif key > current.key:

                # اگر فرزند راست خالی باشد، گره جدید را آنجا قرار می‌دهیم.
                if current.right is None:
                    current.right = new_node
                    self.size += 1
                    return

                # در غیر این صورت بررسی را از فرزند راست ادامه می‌دهیم.
                current = current.right

            else:
                # در صورت تکراری بودن کلید، فقط مقدار آن به‌روزرسانی می‌شود.
                current.value = value
                return

    def height(self):
        # ارتفاع درخت خالی برابر صفر است.
        if self.root is None:
            return 0

        # برای محاسبه ارتفاع، از پیمایش غیر بازگشتی استفاده می‌کنیم.
        # هر عضو پشته شامل یک گره و عمق آن گره است.
        stack = [(self.root, 1)]

        # بیشترین عمق مشاهده‌شده را نگهداری می‌کنیم.
        max_depth = 0

        while stack:
            node, depth = stack.pop()

            # اگر عمق فعلی بیشتر باشد، مقدار بیشینه را به‌روزرسانی می‌کنیم.
            max_depth = max(max_depth, depth)

            # اگر فرزند چپ وجود داشته باشد، آن را به پشته اضافه می‌کنیم.
            if node.left is not None:
                stack.append((node.left, depth + 1))

            # اگر فرزند راست وجود داشته باشد، آن را به پشته اضافه می‌کنیم.
            if node.right is not None:
                stack.append((node.right, depth + 1))

        return max_depth


# --------------------------------------------------
# تابع اصلی اجرای آزمایش‌ها و مقایسه دو درخت
# --------------------------------------------------

def main():

    # ثابت کردن Seed برای تولید داده‌های تصادفی قابل تکرار
    random.seed(RANDOM_SEED)

    # ایجاد 100 هزار کلید مرتب از 1 تا 100000
    sorted_keys = list(range(1, N + 1))

    # ایجاد یک کپی از کلیدها و به‌هم‌ریختن ترتیب آن‌ها
    # این مجموعه برای آزمایش ورودی تصادفی استفاده می‌شود.
    random_keys = sorted_keys.copy()
    random.shuffle(random_keys)

    # دو نوع ورودی مورد بررسی قرار می‌گیرند:
    # ورودی مرتب و ورودی تصادفی
    datasets = [
        ("Sorted", sorted_keys),
        ("Random", random_keys)
    ]

    # نتایج چهار آزمایش در این لیست ذخیره می‌شوند.
    results = []

    # محاسبه لگاریتم پایه 2 تعداد کلیدها
    # این مقدار برای مقایسه ارتفاع درخت‌ها استفاده می‌شود.
    log_value = math.log2(N)

    print("=" * 65)
    print("AVL TREE VS SIMPLE BST BENCHMARK")
    print("=" * 65)

    print(f"Number of keys: {N:,}")
    print(f"log2(N): {log_value:.2f}")
    print()

    # اجرای آزمایش برای هر دو نوع ورودی
    for data_name, keys in datasets:

        print(f"Testing {data_name} input...")

        # ==========================================
        # آزمایش اول: درج داده‌ها در درخت AVL
        # ==========================================

        # ایجاد یک درخت AVL خالی
        avl = AvlTree()

        # ثبت زمان شروع آزمایش
        start = time.perf_counter()

        # درج تمام کلیدها در درخت AVL
        for key in keys:
            avl.insert(key, key)

        # محاسبه زمان سپری‌شده برای درج
        avl_time = time.perf_counter() - start

        # اندازه‌گیری ارتفاع نهایی درخت AVL
        avl_height = avl.height()

        # ذخیره نتایج آزمایش AVL
        results.append({
            "tree": "AVL",
            "input": data_name,
            "n": avl.size,
            "time_seconds": avl_time,
            "height": avl_height
        })

        print(
            f"  AVL: time = {avl_time:.4f} s, "
            f"height = {avl_height}, size = {avl.size}"
        )

        # ==========================================
        # آزمایش دوم: درج داده‌ها در BST ساده
        # ==========================================

        # ایجاد یک درخت جست‌وجوی دودویی معمولی
        bst = SimpleBST()

        # ثبت زمان شروع آزمایش
        start = time.perf_counter()

        # درج تمام کلیدها در BST ساده
        for key in keys:
            bst.insert(key, key)

        # محاسبه زمان سپری‌شده برای درج
        bst_time = time.perf_counter() - start

        # محاسبه ارتفاع نهایی درخت BST
        bst_height = bst.height()

        # ذخیره نتایج آزمایش BST
        results.append({
            "tree": "Simple BST",
            "input": data_name,
            "n": bst.size,
            "time_seconds": bst_time,
            "height": bst_height
        })

        print(
            f"  BST: time = {bst_time:.4f} s, "
            f"height = {bst_height}, size = {bst.size}"
        )

        print()

    # --------------------------------------------------
    # ذخیره نتایج آزمایش‌ها در فایل CSV
    # --------------------------------------------------

    # فایل CSV را می‌توان با Excel باز کرد و نتایج را بررسی کرد.
    with open("benchmark_results.csv", "w", newline="") as file:

        # مشخص کردن ستون‌های فایل خروجی
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "tree",
                "input",
                "n",
                "time_seconds",
                "height"
            ]
        )

        # نوشتن عنوان ستون‌ها
        writer.writeheader()

        # نوشتن نتایج چهار آزمایش
        writer.writerows(results)

    # --------------------------------------------------
    # نمایش جدول نهایی نتایج در محیط CMD
    # --------------------------------------------------

    print("=" * 65)
    print("FINAL RESULTS")
    print("=" * 65)

    print(
        f"{'Tree':<15} "
        f"{'Input':<10} "
        f"{'Time (s)':<15} "
        f"{'Height':<12}"
    )

    print("-" * 65)

    # نمایش اطلاعات هر آزمایش
    for result in results:

        print(
            f"{result['tree']:<15} "
            f"{result['input']:<10} "
            f"{result['time_seconds']:<15.4f} "
            f"{result['height']:<12}"
        )

    print("-" * 65)

    # نمایش مقدار مرجع لگاریتمی برای مقایسه ارتفاع
    print(f"log2(N) = {log_value:.2f}")

    # اعلام محل ذخیره نتایج
    print("Results saved to benchmark_results.csv")


# اجرای تابع main فقط زمانی که این فایل مستقیماً اجرا شود.
if __name__ == "__main__":
    main()