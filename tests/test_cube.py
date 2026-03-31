from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:8000/"

def test_cube(page: Page):
    page.goto(BASE_URL)
    placeholder = page.get_by_placeholder('Enter a number')
    placeholder.fill('5')

    page.get_by_role(
        'button',name = 'Calculate Cube'
    ).click()

    result = page.locator("id=result")

    expect(result).to_contain_text('Cube of 5 is 125')

    
def test_empty(page: Page):
    page.goto(BASE_URL)
    placeholder = page.get_by_placeholder('Enter a number')

    page.get_by_role(
        'button',name = 'Calculate Cube'
    ).click()

    result = page.locator('id=result')

    expect(result).to_contain_text('Please enter a number!')

