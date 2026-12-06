import streamlit as st

# 1. 앱 기본 설정과 메뉴 데이터
st.set_page_config(page_title='첫걸음 | 키오스크 연습', page_icon='🌱', layout='centered')
MENUS = {
    '카페': [('☕','아메리카노',2500),('🥛','카페라테',3500),('🍫','초코라테',4000),('🍓','딸기주스',4500),('🍋','레몬에이드',4000),('🍰','치즈케이크',5000)],
    '패스트푸드': [('🍔','불고기버거',4500),('🍔','치즈버거',5000),('🍗','치킨버거',5500),('🍟','감자튀김',2000),('🥤','콜라',1800),('🍦','아이스크림',2000)]
}
MISSIONS = {'카페': ('아메리카노','차갑게','포장', '카드'), '패스트푸드': ('불고기버거','세트','매장', '카드')}
# 2. 화면이 바뀌어도 유지되는 상태
DEFAULTS = dict(step=0, shop='카페', mode='따라하기', place='', selected=None, cart=[], payment='', help_count=0, show_help=False)
for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value.copy() if isinstance(value,list) else value
s = st.session_state

def go(step):
    s.step = step
    s.show_help = False
    st.rerun()

def reset():
    for key,value in DEFAULTS.items():
        s[key] = value.copy() if isinstance(value,list) else value
    st.rerun()

def total():
    return sum(item['price'] * item['qty'] for item in s.cart)

def money(value):
    return f'{value:,}원'

def options(name):
    if s.shop == '카페' and name in ['아메리카노','카페라테','초코라테']:
        return ['따뜻하게','차갑게']
    if s.shop == '패스트푸드' and '버거' in name:
        return ['단품','세트']
    return ['기본']

def mission_results():
    name,option,place,payment = MISSIONS[s.shop]
    return [('메뉴와 옵션', any(x['name']==name and x['option']==option for x in s.cart)),
            ('정확한 수량', sum(x['qty'] for x in s.cart)==1),
            ('이용 방법',s.place==place),('결제 방법',s.payment==payment)]

# 3. 접근성 디자인
large = st.toggle('큰 글씨 모드', value=True, key='large_text')
font = 21 if large else 16
st.markdown(f'''<style>
.stApp {{background:#F7FAF5;color:#20392C;}}
.block-container {{max-width:850px;padding-top:2rem;}}
.stApp p,.stApp label,.stApp li {{font-size:{font}px;}}
.stButton button {{min-height:64px;font-size:{font}px;border:2px solid #376348;border-radius:14px;background:#FFFFFF;color:#20392C;}}
.stButton button p {{font-size:{font}px;font-weight:600;}}
.stButton button:hover {{background:#E3F0E3;color:#20392C;}}
.stButton button:focus-visible {{outline:3px solid #205BA0;outline-offset:3px;}}
h1,h2,h3 {{color:#20392C !important;}}
</style>''', unsafe_allow_html=True)
st.title('🌱 첫걸음')
st.caption('누구나, 자신의 속도로 배우는 키오스크')
st.info('연습용 프로그램입니다. 실제 주문이나 결제는 이루어지지 않습니다.')

# 4. 첫 화면
if s.step == 0:
    st.header('어떤 키오스크를 연습할까요?')
    s.shop = st.radio('연습 장소', list(MENUS), horizontal=True)
    s.mode = st.radio('연습 방법', ['따라하기','실전 연습'])
    st.write('따라하기: 안내를 읽으며 주문합니다.' if s.mode=='따라하기' else '실전 연습: 미션에 맞춰 혼자 주문합니다.')
    if st.button('연습 시작하기', use_container_width=True):
        go(1)
    st.stop()

# 공통 진행 표시와 도움말
steps = ['시작','이용 방법','메뉴 선택','옵션 선택','장바구니','가상 결제','학습 결과']
st.progress(s.step/6, text=f'{s.step}/6 단계 · {steps[s.step]}')
st.caption(f'{s.shop} 키오스크 · {s.mode} 모드')
if s.mode=='실전 연습' and s.step<6:
    name,option,place,payment = MISSIONS[s.shop]
    st.warning(f'연습 미션: {name}({option}) 1개를 {place} 이용으로 선택하고 {payment}로 결제해 보세요.')
hints = {1:'매장에서 드시려면 매장, 가져가시려면 포장을 누르세요.',2:'원하는 메뉴 버튼을 누르면 옵션 선택 화면으로 이동합니다.',3:'원하는 옵션과 수량을 고른 뒤 장바구니에 담으세요.',4:'주문 내역을 확인하세요. 수량을 바꾸거나 삭제할 수 있습니다.',5:'결제 수단을 선택한 뒤 가상 결제 버튼을 누르세요. 실제 돈은 사용되지 않습니다.'}
if s.step<6:
    if s.mode=='따라하기':
        st.success('💡 안내: '+hints[s.step])
    else:
        if st.button('❔ 도움말 보기'):
            s.help_count += 1
            s.show_help = True
        if s.show_help:
            st.info(hints[s.step])

# 5. 주문 단계별 기능
if s.step==1:
    st.header('어디에서 드시나요?')
    for place,label in [('매장','🍽️ 매장에서 먹기'),('포장','🛍️ 포장하기')]:
        if st.button(label,use_container_width=True):
            s.place=place
            go(2)
elif s.step==2:
    st.header('메뉴를 선택해 주세요')
    for i in range(0,len(MENUS[s.shop]),2):
        cols=st.columns(2)
        for col,item in zip(cols,MENUS[s.shop][i:i+2]):
            emoji,name,price=item
            if col.button(f'{emoji} {name} · {money(price)}',key=name,use_container_width=True):
                s.selected=item
                go(3)
    if s.cart and st.button(f'장바구니 보기 ({money(total())})',use_container_width=True):
        go(4)
elif s.step==3:
    emoji,name,price=s.selected
    st.header(f'{emoji} {name}')
    option=st.radio('옵션 선택',options(name))
    qty=st.number_input('수량',min_value=1,max_value=10,value=1,step=1)
    unit=price+(2500 if option=='세트' else 0)
    st.write(f'선택 금액: **{money(unit*qty)}**')
    if st.button('장바구니에 담기',use_container_width=True):
        s.cart.append(dict(name=name,option=option,price=unit,qty=int(qty)))
        go(4)
elif s.step==4:
    st.header('주문 내용을 확인해 주세요')
    st.write(f'이용 방법: **{s.place}**')
    for i,item in enumerate(s.cart):
        with st.container(border=True):
            st.subheader(f"{item['name']} · {item['option']}")
            st.write(f"{item['qty']}개 · {money(item['price']*item['qty'])}")
            a,b,c=st.columns(3)
            if a.button('− 1개',key=f'minus{i}',disabled=item['qty']<=1,use_container_width=True):
                item['qty']-=1
                st.rerun()
            if b.button('+ 1개',key=f'plus{i}',disabled=item['qty']>=10,use_container_width=True):
                item['qty']+=1
                st.rerun()
            if c.button('삭제',key=f'del{i}',use_container_width=True):
                s.cart.pop(i)
                st.rerun()
    st.subheader(f'총 금액: {money(total())}')
    if st.button('메뉴 더 담기 / 옵션 다시 선택',use_container_width=True):
        go(2)
    if st.button('이용 방법 변경',use_container_width=True):
        go(1)
    if st.button('결제하기',disabled=not s.cart,use_container_width=True):
        go(5)
elif s.step==5:
    st.header('결제 방법을 선택해 주세요')
    st.subheader(f'결제할 금액: {money(total())}')
    method=st.radio('결제 수단',['카드','간편결제'])
    st.write('실제 카드 정보나 비밀번호를 입력하지 않아도 됩니다.')
    if st.button('가상 결제 완료하기',use_container_width=True):
        s.payment=method
        go(6)
elif s.step==6:
    st.success('🎉 주문 연습을 완료했습니다!')
    st.header('학습 결과')
    st.write('이용 방법: '+s.place+' / 결제 방법: '+s.payment)
    for item in s.cart:
        st.write(f"{item['name']} · {item['option']} · {item['qty']}개")
    st.subheader(f'연습 결제 금액: {money(total())}')
    if s.mode=='실전 연습':
        results=mission_results()
        score=sum(ok for _,ok in results)
        st.metric('미션 달성 항목',f'{score}/4')
        for label,ok in results:
            st.write(('✅ ' if ok else '🔁 다시 확인: ')+label)
        st.write(f'도움말 사용 횟수: {s.help_count}회')
        if score==4:
            st.success('미션을 모두 달성했어요!')
        else:
            st.info('틀려도 괜찮아요. 미션 조건을 확인하고 다시 연습해 보세요.')
    else:
        st.write('모든 주문 단계를 경험했습니다. 다음에는 실전 연습에 도전해 보세요.')
    if st.button('다시 연습하기',use_container_width=True):
        reset()

# 6. 뒤로 가기와 초기화
if 1<=s.step<6:
    st.divider()
    a,b=st.columns(2)
    previous={1:0,2:1,3:2,4:2,5:4}
    if a.button('← 이전 단계',use_container_width=True):
        if s.step==1:
            reset()
        else:
            go(previous[s.step])
    if b.button('처음부터 다시',use_container_width=True):
        reset()
