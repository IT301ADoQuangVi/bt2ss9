"""Nghiệp vụ danh sách Xem tiếp của FPT Play."""

MAX_SHOWS = 5


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    """Danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Chuyển danh sách thành chuỗi các node nối bằng mũi tên."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm node vào đầu và cập nhật tail nếu danh sách đang rỗng."""
        new_node = Node(value, self.head)
        self.head = new_node
        if self.tail is None:
            self.tail = new_node

    def add_last(self, value):
        """Thêm node vào cuối danh sách."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def count(self):
        """Đếm số node bằng cách duyệt danh sách."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Trả về vị trí đầu tiên của value, bắt đầu từ 0; không có trả None."""
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return None

    def remove(self, value):
        """Xóa node đầu tiên mang value và duy trì đúng head, tail."""
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                if self.head is None:
                    self.tail = None
                current.next = None
                return True
            previous = current
            current = current.next
        return False


def make_list():
    """Tạo danh sách mẫu gồm bốn chương trình."""
    shows = ContinueList()
    for title in ["Cà phê sáng", "V-League vòng 5", "Thời sự 19h", "Phim tối thứ Bảy"]:
        shows.add_last(title)
    return shows


def check_title(text):
    """Chuẩn hóa tên và kiểm tra độ dài từ 1 đến 40 ký tự."""
    title = text.strip()
    if not title or len(title) > 40:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    return title


def watch(shows, text):
    """Đưa chương trình lên đầu, không tạo bản trùng và giữ tối đa năm node."""
    title = check_title(text)
    position = shows.find(title)
    if position == 0:
        return None
    if position is not None:
        shows.remove(title)
    shows.add_first(title)

    if shows.count() > MAX_SHOWS:
        oldest = shows.tail.value
        shows.remove(oldest)
        return oldest
    return None


def finish(shows, text):
    """Xóa chương trình đã xem xong hoặc báo lỗi nếu không tồn tại."""
    title = check_title(text)
    if not shows.remove(title):
        raise ValueError(f"Không có {title} trong danh sách xem tiếp")
    return title


def next_show(shows):
    """Lấy chương trình ở đầu danh sách; danh sách rỗng trả None."""
    if shows.head is None:
        return None
    return shows.head.value
