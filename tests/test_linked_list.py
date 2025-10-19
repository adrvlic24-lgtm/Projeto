from datetime import date

from tads import LinkedList, Task, TaskStatus


def test_linked_list_crud_and_reorder():
    ll = LinkedList[Task]()
    assert len(ll) == 0

    # append
    ll.append(Task("B", date(2025, 1, 10), status=TaskStatus.TODO))
    ll.append(Task("A", date(2025, 1, 5), status=TaskStatus.IN_PROGRESS))
    ll.append(Task("C", date(2025, 1, 20), status=TaskStatus.DONE))
    assert len(ll) == 3

    # get/set
    assert ll.get(1).name == "A"
    t = ll.get(1)
    t.name = "A*"
    ll.set(1, t)
    assert ll.get(1).name == "A*"

    # move up/down
    ll.move_up(2)  # C up -> B, C, A*
    assert [t.name for t in ll.to_list()] == ["B", "C", "A*"]
    ll.move_down(0)  # B down -> C, B, A*
    assert [t.name for t in ll.to_list()] == ["C", "B", "A*"]

    # insert/remove
    ll.insert_at(1, Task("X", date(2025, 2, 1)))
    assert [t.name for t in ll.to_list()] == ["C", "X", "B", "A*"]
    removed = ll.remove_at(2)
    assert removed.name == "B"
    assert [t.name for t in ll.to_list()] == ["C", "X", "A*"]


