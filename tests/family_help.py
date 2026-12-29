"""Sign-up steps shared by the browser tests. account(): who signs up, name, e-mail, password and the code of the preview (123456);
permissions(): the boxes needed to learn, then the choices; child_yes(): the child's own answer on the first visit."""
def account(pg, name, email, who='self', password='password123'):
    pg.wait_for_selector('#whoParent'); pg.click('#whoSelf' if who == 'self' else '#whoParent')
    pg.fill('#suName', name); pg.fill('#suEmail', email); pg.fill('#suPw', password); pg.click('#suNext1')
    pg.wait_for_selector('#suCode'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#suYear')
def permissions(pg, *extra):
    pg.wait_for_selector('#suTerms')
    for i in ('#suGuardian', '#suTerms', '#suData'):
        if pg.query_selector(i): pg.check(i)
    pg.click('#suNext4'); pg.wait_for_selector('#suNext5')
    for k in extra: pg.check('#suOpt-' + k)
    pg.click('#suNext5'); pg.wait_for_selector('.su-plan')
def child_yes(pg):
    pg.wait_for_selector('#childYes'); pg.click('#childYes'); pg.wait_for_selector('#childGate', state='detached')
