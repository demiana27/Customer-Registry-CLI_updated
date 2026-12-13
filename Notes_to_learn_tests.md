### `@patch` and `mocked_input`

`@patch` temporarily replaces an object with a Mock object during a test.

**Example:**

```python
@patch("builtins.input", return_value="101")
def test_search(self, mocked_input):
    main.search_customer()
```

**How it works:**

- `builtins.input` refers to Python's original input function.
- `return_value="101"` makes the mocked input return `"101"` whenever it is called.
- `@patch` creates a Mock object and passes it to the test method.
- `mocked_input` is the parameter that receives this Mock object.

**Why do we need `mocked_input`?**

We must receive the injected Mock argument when using `@patch` as a decorator, even if we do not use the variable inside the test.

We can also use it to check how the mocked function was called:

```python
mocked_input.assert_called_once()
mocked_input.call_count
```

**Remember:**
`@patch` controls the behavior of the original function, while `mocked_input` gives us access to the Mock object itself.
