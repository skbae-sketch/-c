import streamlit as st
import streamlit.components.v1 as components
import json

# 1. 앱 기본 설정과 메뉴 데이터
st.set_page_config(page_title='첫걸음 | 키오스크 연습', page_icon='🌱', layout='centered')
MENUS = {
    '카페': [('☕','아메리카노',2500),('🥛','카페라테',3500),('🍫','초코라테',4000),('🍓','딸기주스',4500),('🍋','레몬에이드',4000),('🍰','치즈케이크',5000)],
    '패스트푸드': [('🍔','불고기버거',4500),('🍔','치즈버거',5000),('🍗','치킨버거',5500),('🍟','감자튀김',2000),('🥤','콜라',1800),('🍦','아이스크림',2000)]
}
MISSIONS = {'카페': ('아메리카노','차갑게','포장', '카드'), '패스트푸드': ('불고기버거','세트','매장', '카드')}
# V2: 쉬운 용어 사전과 메뉴 사진 (외부 이미지가 실패해도 메뉴 버튼은 유지)
WORDS = {
    '키오스크': '직원에게 직접 주문하지 않고 화면을 눌러 주문하는 기계입니다.',
    '테이크아웃 / 포장': '음식을 매장에서 먹지 않고 가져가는 것입니다.',
    'HOT / ICE': '따뜻한 음료 / 차가운 음료입니다.',
    '단품': '햄버거처럼 음식 하나만 주문하는 것입니다.',
    '세트': '햄버거와 감자튀김, 음료 등을 함께 주문하는 것입니다.',
    '사이드 메뉴': '주문한 음식과 함께 먹는 추가 음식입니다.',
    '장바구니': '결제하기 전에 선택한 메뉴를 모아 두는 곳입니다.',
    '간편결제': '휴대전화 등의 결제 서비스를 이용하는 방법입니다.',
    '샷 추가': '커피 원액을 더 넣어 맛을 진하게 만드는 것입니다.',
    '디카페인': '카페인 함량을 줄인 커피입니다.'
}
# 외부 사진 대신 메뉴별 직접 그린 벡터 그림을 사용해 연결 오류를 방지한다.
ART = {
'아메리카노': '<path d="M52 42h56l-8 80H60z" fill="#a86b3b"/><path d="M57 58h46l-6 58H63z" fill="#55301e"/><path d="M48 42h64" stroke="#333" stroke-width="6"/><path d="M88 42l15-28" stroke="#477a5b" stroke-width="5"/><path d="M64 55l13 10 12-12" fill="none" stroke="#e5c8a5" stroke-width="5"/>',
'카페라테': '<path d="M43 45h70v40q0 34-35 34T43 85z" fill="#e8d4b2" stroke="#604b3d" stroke-width="3"/><path d="M113 55q35-4 22 26-5 10-22 10" fill="none" stroke="#604b3d" stroke-width="6"/><ellipse cx="78" cy="46" rx="35" ry="12" fill="#b17a44"/><path d="M78 52q-30-17 0-14 30-3 0 14" fill="#fff5dc"/>',
'초코라테': '<path d="M45 40h70v54q0 27-35 27T45 94z" fill="#885637"/><ellipse cx="80" cy="40" rx="35" ry="12" fill="#4e2e20"/><path d="M115 55q35 0 14 28h-14" fill="none" stroke="#885637" stroke-width="7"/><path d="M60 35q20-22 40 0" fill="#fff1df"/>',
'딸기주스': '<path d="M50 38h60l-10 82H60z" fill="#e66f85"/><ellipse cx="80" cy="38" rx="30" ry="8" fill="#ff9aab"/><path d="M90 40l12-25" stroke="#477a5b" stroke-width="5"/><path d="M115 85q-20-18-28 2 2 25 16 30 16-11 12-32" fill="#c83142"/><path d="M93 84l8-10 10 10" fill="#477a5b"/>',
'레몬에이드': '<path d="M50 38h60l-10 82H60z" fill="#f2d46c"/><path d="M90 40l12-25" stroke="#477a5b" stroke-width="5"/><circle cx="106" cy="38" r="20" fill="#f8e98b" stroke="#d6ad36" stroke-width="4"/><path d="M106 20v36M88 38h36" stroke="#fff8cc" stroke-width="3"/>',
'치즈케이크': '<path d="M30 87l90-38 12 49-90 25z" fill="#deb16f"/><path d="M30 75l90-38 12 43-90 28z" fill="#fff0b6"/><path d="M30 75l12 33v15l-12-36z" fill="#e7c88a"/><circle cx="100" cy="49" r="9" fill="#c94b54"/>',
'감자튀김': '<path d="M48 28v65M63 17v70M78 24v65M93 15v70M108 29v60" stroke="#e6b741" stroke-width="12" stroke-linecap="round"/><path d="M43 64h74l-12 59H55z" fill="#ce4b43"/><path d="M65 88h30" stroke="#fff0b6" stroke-width="5"/>',
'콜라': '<path d="M50 36h60l-10 87H60z" fill="#a83c3b"/><path d="M47 36h66" stroke="#eee" stroke-width="7"/><path d="M84 35l14-22" stroke="#555" stroke-width="5"/><path d="M56 76q24-25 48 0" fill="none" stroke="white" stroke-width="7"/>',
'아이스크림': '<path d="M56 76h48l-24 54z" fill="#d9a568"/><path d="M60 83l29 30M98 83l-29 30" stroke="#ac7744" stroke-width="3"/><path d="M52 76q-10-20 14-26-8-18 14-23 22 5 14 23 24 6 14 26z" fill="#fff2d8" stroke="#cbbca1" stroke-width="2"/>'
}

def menu_art(name):
    filling = '#b87b42' if name == '치킨버거' else '#67412b'
    cheese = '<path d="M34 77h92l-24 15-20-10-22 10z" fill="#f8d24e"/>' if name == '치즈버거' else ''
    burger = f'<path d="M30 62q4-38 50-38t50 38z" fill="#dda65e"/><path d="M31 68q14-10 25 0t24 0 24 0 25 0" stroke="#67984d" stroke-width="9" fill="none"/><rect x="31" y="77" width="98" height="19" rx="9" fill="{filling}"/>{cheese}<path d="M30 101h100q-3 22-50 22t-50-22" fill="#dda65e"/><path d="M58 43l7-3M88 35l7 3M105 47l7-3" stroke="#fff2cc" stroke-width="4"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 140" width="100%" height="110" role="img" aria-label="{name} 메뉴 그림"><rect width="160" height="140" rx="18" fill="#eef3e9"/>{ART.get(name,burger)}</svg>'

def voice(text):
    # 브라우저 내장 음성 합성: 서버나 유료 API에 개인정보를 전송하지 않는다.
    payload = json.dumps(text, ensure_ascii=False).replace('<', '\u003c')
    components.html(f"""<button id="speak" style="font-size:19px;padding:12px 18px;border:2px solid #376348;border-radius:12px;background:white;color:#20392c;cursor:pointer">🔊 음성 안내 듣기</button> <button id="stop" style="font-size:17px;padding:12px;border:1px solid #376348;border-radius:12px;background:white;color:#20392c">정지</button><p id="msg" role="status" style="font:15px sans-serif;color:#20392c;margin:4px"></p><script>
    const msg=document.getElementById('msg');
    document.getElementById('speak').onclick=()=>{{
      if(!('speechSynthesis' in window)){{msg.textContent='이 브라우저는 음성 안내를 지원하지 않습니다.';return;}}
      window.speechSynthesis.cancel();
      const u=new SpeechSynthesisUtterance({payload});u.lang='ko-KR';u.rate=0.85;
      const ko=window.speechSynthesis.getVoices().find(v=>v.lang.startsWith('ko'));if(ko)u.voice=ko;
      u.onerror=()=>{{msg.textContent='음성 재생이 어렵습니다. 화면의 글 안내를 이용하세요.';}};
      window.speechSynthesis.speak(u);
    }};
    document.getElementById('stop').onclick=()=>{{if('speechSynthesis' in window)window.speechSynthesis.cancel();}};
    </script>""", height=100)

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
st.caption('천천히, 하나씩. 누구나 할 수 있어요.')
st.info('연습용 프로그램입니다. 실제 주문이나 결제는 이루어지지 않습니다.')

# V2: 모든 화면에서 이용 가능한 용어 사전
with st.expander('📖 쉬운 키오스크 용어 사전'):
    term = st.selectbox('모르는 단어를 선택하세요', list(WORDS), key='dictionary_word')
    st.write(WORDS[term])

# 4. 첫 화면
if s.step == 0:
    st.header('어떤 키오스크를 연습할까요?')
    voice('연습할 장소와 연습 방법을 선택한 뒤 연습 시작하기 버튼을 누르세요.')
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
        voice(hints[s.step])
    else:
        if st.button('❔ 도움말 보기'):
            s.help_count += 1
            s.show_help = True
        if s.show_help:
            st.info(hints[s.step])
            voice(hints[s.step])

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
            col.markdown(menu_art(name), unsafe_allow_html=True)
            if col.button(f'{emoji} {name} · {money(price)}',key=name,use_container_width=True):
                s.selected=item
                go(3)
    if s.cart and st.button(f'장바구니 보기 ({money(total())})',use_container_width=True):
        go(4)
elif s.step==3:
    emoji,name,price=s.selected
    st.header(f'{emoji} {name}')
    st.markdown(menu_art(name), unsafe_allow_html=True)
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
    voice('주문 연습을 완료했습니다. 주문 내용과 학습 결과를 확인하세요.')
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
