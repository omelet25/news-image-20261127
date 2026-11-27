#!/usr/bin/env python3
"""THE WORLD LEDGER - one page of world news for Friday 27 November 2026.

Renders a broadsheet front page at 4096x4096 and downsamples it by 4x4 box
averaging to a 1024x1024 PNG written to $MAKEFUN_OUTPUT_DIR/entry.png
(or /output/entry.png when the variable is unset).

Fonts: real glyph outlines from the Liberation family (Serif Bold for
headlines, Sans and Sans Bold for text), subset to the characters used on
this page and embedded below as data. Liberation is Copyright (c) 2007-2012
Red Hat, Inc. and is licensed under the SIL Open Font License 1.1; the
embedded data is a subset embedding of those outlines, not a renamed font.
Only the Python standard library is used, and nothing outside this file is
read at run time.
"""
import base64
import json
import math
import os
import struct
import zlib

FONT_B85 = "c-ri}3A|2a*FV0lz4sX$C&!p6nMtOQIb)_{3Lzn6p30PYIFU#kV`iZ;Pf3!gB*e*7sf3WJkf9{gIrp{x-?jE8sor1uJk|R?pa1iGcFuj@d$@)*eAl?$h{vloh^^MLGEuElkwnuRB4>$1o{2Z}IG%{-xzkO4q8N%c4fzCbz*lpq6%kd#Q5AnZ9sEV~G|$Da>v3%0xjZM<@p|A+PJCE7gWK{do0X@@ojf{m$5$RXbf0s|%;eR!9rwV!YMYt%63$qI&(Hdwxedwx2GSb*x46m5>HN=fCyF)kG+xi|Wm4dCO?)2bf2LV-8o$VO@!#F{7@Z0}Gh-}fvRj;Y+GBcE36m9LaVekqjL-38ayTOu-~`G@WGd2AI3pKVqx*S3E#?oX5?g$KnwwB%9zb3A9eq+?9OG#ZM!A&ao<pg<K5r;Z<r_4U4-wfjJRjeDL*w`aW#L&=kUyp{eE&2J<~`INPprr9Q5jxD+4*Ihxf(}(&WHcU@=y5tIi5k(zuJ*vI}AlSKbV?$KoS0$s$qYM@>`Sz_bNwEQc7w`aYZQ76!x%({27M6i5}rkDVC38=zaMuzRb(`)gqC2yyrZRNp~i4SBJHysj^d1?o;jw+-r=*nsZAWt>}F`3!h9kQyqWJ!7-m}U^>yxi*hba#OULA8_wN<V-JtOe>>r5N5yzJmBblkaFn89u?{7VsA!tv{-f=?!Tnq6{qc!b(d+acEeM`5k89*M6dm44&cB;ygfDR^x0l8%BFo5Ic|4EfrTj8~Y6jWGRE%DrNLtAgC=)KIXb$UEeZUj>TRz3}c?%cih1lG$xePtW-{H5-_Idnw6g|uJc!>QOgFlbsXWEDh<!A+V7zZNl0759t!)OA&dke>C+6wY`2Y<bZV*_`6Yg5bDJxb=hLXGJYeDwnLvpLO1-pHR}n0@e&S8?>9vD~K)QF7-&uaXRn@?)?S!DY26A7&`L(E`VE7V5_UcpEQ{HBM;*Hk)+^n>kAir8Zs61$>u=irFL7jdM{mW$Lk*VJFT`*LkX`j~o7g;{tUu_2?*FqmQVgo--e;J(2V9E_<X%Yts8sWm_BP_M~Q*c{lo+ikaN_d<MsP-eq#|MEVNkUQN&00j4^_$*7}!OUFQ*il^B(IXg$>tcDTeeog^5j$-XrPA@{nRJ6x9Ex%4*m}1n#?xv=g?iXPG^t|4blc(^zc8keIC#WSCwmW!{DaA|pH7>~PdgDMc&Nv6+%63t)LT0k<s$yfDc||`@5ix<^JDbV6_dPhq!7$R8RRmVxw)_ydt~Bq$Z_TL!rNIEoQxU3#&pB}13r5Pu`zRxL^Z|Tsh@%qDsiG3G5svOWDPuk(OXX25GaBElaMJ3d8t9Xv4c)C=^>?>FxV0B%@MYMOG$s(D$=y}XJfctyTLY&T!0~`-i*qn6Q-{7XPh)?GKF9I3eM1<^iI?-SX6sEV2rvjtrSWT6kxe+(Q$>j3SP`f=s+)8W>KJo!XE`YE44=lyOF}7hK^xO)$^hZ<6U$m)?q&cTp|Ln4LN3YbE+R@=p{KrwlbhqNu{4)v(<|VLs`MegAB5u>o<bua_=rE0(SQ$+;rN2f^J3kvB2*7FHyt8b1cC7D_l&VY2oq1`_1uU%aSP50LAeB<X7NI2B2oH;NgZVn`P}v98JrkvZ*U1AFi3Oa8uS2PHdQesqK7#jJ;8e+Hz8ngyhJmVdGU!S(NIX5NFGBG`fGQHjwdM`yDT!lpYHWcdY<3FJwMjnI*P%c|JC5zL(sfJsR-L+wkYArg7@R@+=K`4In#jmpUM5$rB}$`&4wl!PPuA-(#w;DzR>l1!)fkL)19QGi8MlqsTfC4m{Z*qCE1;#sIBc0nqyuh$|4iL-+bd{1V0mf$B*D_h(|0y80Y1C|6mdF@>%N1r>GD<f2&V_82_2eqoK4!0<Ke0BfIkxtAce_IvaH)*+XyZ#OBff${hRHnXEFEjP6z=R9q0kBP&BfGXyRtH;`RM#K%`O)RX}Q%@f6=dUOI~vUabm9RB(c9P%)OeB@#L0u%p?J3K>$sY{?QwsX<g%MC<QW}*5@vZX*=q(?ljqG|kgK;Cb&h>b+B$%a^0Rwo(la^DZOD9(LSXYp3(YGP_mg?SbCT7)j*8zaadz5A*w8h9eV!tHoAAEsUy-2lcMAnb`Nb8fB()IheT-fjr~^E?Q9HTWeTI6ODVdxmZibQ&F?wGgeO#D9RR#@0*?j+|>CcxVQ%q%ph%x0Fe*Wsn!QRuvbE2h~@GBk;m-sL^O=s0@l;;P<I7fP<(Bg6<ONFi6M?I)6OGk}pmwQZM0R2b5UK1@qG`ItyYF9rV47LnzY9Ufs__?Z=#&TQin~!EW4*@+%cTf%EcndCCcu_%xrSg81B3dE#e~-f5o3hj=>9hm_>P^i}L-JSNJtaB)|ATz9v&ij>s&FQkXb&KpcF-RaH(?F4~Fn>rASBJ^InB^IlJEnEGuSd?p==YDg|Q~0}vNG}{Mu?3{U_NFM+M?H48mr)wWxuqW-<WjuzmVRia`a$NGUG>8^z;OF01E}w&es~1y7pofNaZ!q@A4F9}P<v+}zG>>NHJ^(r3K=`rVJk4aN1QhfVA{Li$%#+hlWM3S7#|~FxuW)a1YeDd@o&{pq0=~*Os^1`p8EG%D;i-zoNRuydGD^*H@*4ZjL?nUZc5|ajCe|BOkya`79cVTR}54jvJA&2{!&HXLS=-!7*Bp-M)Q$M2LU(Tz(S?CCx69@`SfE0+C{)#C>s&(0DEv1E^ptmtN3BY1_0C%CjlJq!X0Pv3g9nN-k2qtkNN~K`)6p9x9A&a20>gxq^%$(MutxCRS@JQ6&>eroS{^FRJW&v3Y)pq%s_P!FcSS_Pndf+T*x1zoC#r7%t9GhKz)9cCfWnglTQ((A5Fqs9B|-EScw9_j6Hd*{gP*JJ)C(Tu2@7Hxw?^2KvJ9gjbrwh_sN=+_yk~J`q)jMrk+tHN6}P<?r}~Uk;`krR`1Y#0l0V)B$E}N`Z-1TB89OK1%wAg&s1neC&3BZ?odjzOr#xPP)8+zSZYg|&0+7P!7a?8#QR`RoRZ%|OM~BMQf7YMGz*2q3bON=$#sT$LpW#XO#{sx5!TqHWbU&r>@VsKjn)wwkGQvPTS1w&%G~zU9SSna-DgJP(~CTihA9RYnx@b<G#=KD{4Li3#bU+M>ZD`@%Rx5e^})FUyJH>bSCd?BFCYyz2JuVWnH%shjC=#1rw_Opz5@|+Ir|Nl5OruvQFz?M=&<dE?sE(CISW{AM;O>zfQ4k5m`<i0;EoSOZ$K!9+xHnP0crIigkn>M2xV+KKWLBQN=QHZ9eraD(w913qQ&6Thk&uOVf*CiH|#QAz=!ety|IN8Tv__$UV29;ItLdpF`_F(y$~h70lK?JFgFP*0Sc`<c<Le+AcgZ95IGjfJZbUKuEep>uCZ_0Rrsp{d7>0`ftCde)X-m`gbHDeF;B|*+n>BXx-Uxui}C>2FNFfXhxGfjMvzQaU=CGlwym%uAERmZHQlE~3Mm<jDoIJD0rh3B=k3dhLQ|nlG2RJ78J#Ex)M+1}qX8*Z55_s?j={9hhfD=tm%*F|kct2wMZoGL*+M+<keZEIX-P1kM}h$@;|grT0c>-I4S^jyocG(cyq5>#N0<{>uDSe}DT*sT#dzzRp{A>87cluazC?q7MHj%ZCA&*^`82J79bAGdL-hf{Db~vmgU8?LQ*_K8CIM5=;pl{QB{MvjL`|o&0)RC<n7<vhb<*Vs8I`O(sm@v^XL-GGc4npBNqY9X+)$RrrgU<txclMO?~{YyAD7<~N5fM4R_-3^a{K+9^dW_Fp)*(r{aw5hZWcl41;Eh3m!W6=--F;7fi(A;pS^=Ox5bGIe(or@Ndkof_@(4@41QG5-wgus3%Up6en_|Fey&4lASSEf{09Sd&`i}ti?~a<WIZy4y%$za@7bKcwN-6@r*0?}1hkTeU>}>@8Np*j<l4%#IUt)Rzfa!IE4S7N;|m>e+BiA*MgKRfgDb?J(mCK=<|1-J;&=mI)9q^uq0+#l7h8Z2+Ac!0zj{EU-~pKAMUIFEDZ3&?5-_S%9u_n4Dy<I2obwOH79*fAX{;IP_H;7cT4ou>%h(owUhRTwSL?OOFlHlyDXsScHlenEqrkUt^Wr=}(v-B#D}nzO`hN|=0A4r~k`{s{!b^+pUg-#w+DvcSi|R0WPy7l7aLSYy0m$`D6torKs5p-76>+stTe-$r=ByL(h@+K-$WXDl)XuW6S?FxL9LEgPBDe8QIM4wd+?5LYM^T(0Gk!~Hbh*lPv5AJz80dhMPI3n*&NjX!9;*GmcyJ!WW3%AM#Nx|<L1CL)F+di|tTOx$BaE>xLp2oTEi?(1N++>VgiK+80SEB+e1$u}5)q4097*G#;O0<i7-CNWZjZEYlVj(ar{@>X{#TYxBz-zeu@o*VaBIu^|G^Z2g$#fm;H+4s6>!Zr_7bl!?QKe!H2y9_GuW4%QoJxL)_ASE6&Fqc#ObYC?m1oK{pvWHp(^D0{^a$7@k-B_nItS!5cb)FkgZFA_i>5Is$)4Pk^x3)dr;N`7*A=a<LW#Oy68h1rMx1Zs2_n{V7AjD0sd-YZB_}qkJbWP)Koj;MX?)Hp@<xRkDdia?9GSh6okc6o&e<uD-r*aZDe7es-HL&EXF02ZQ=0C6CW_buxU++V2QraCF;hzaT@;OH~1XHRD?W0oRDGZRS}G07ztRQ>%5#&GtdAgD9Usaec><L(M>VJRGHjrFf6C2{Unoswe6<6#bi5vCF#Uc%U~~aB#dKH)NqUv#W96z!nord(oq>R>AZR&-{6MV^D@Z;W5QMjqHZXk3f)MI1k|C>QSTa045V-M;0C?<l<A)|!L)L_aex0ej*EmeP8W6<<cVdqtK72oouqC0cNOnCw#pwv)8H0u_*-*-(lJxUO-aywrfkwBI`3xTCxZE{3eFo1)0?v@`Y|=JwF?5$y1C}B00X}1<g(8@4L}C|Gvb458)Kel?G%&6bcR)TOTg%FT_MdU*&^oM(37y3eNyig+;a(Kwnxk+(M<B-bnZ9@Sk^YYxj~^!w{N&vU^_aW+<N%Uf!D?ai-z`?2b`jyqF--XPk&M%o;1{&dOF{FPcxptSpuRt#svdwqP`cc*GvheOPs9Oy{CGE?uF@<oXQ$fjd05LO&mvbb#H{Y-y#8eE)a#!37+>J7w7%JhNWqz{EN@(SL1VGRmG|>U*1?K{<RqY+M04LJxV*lhad|sF8|V_{=Ke0&E5i7UGA&qMZ3niZr6k&1j?Fa?phg%S(a2IPSmo;KUi^+kN2|a7`p4-!_8K&g?+`yoN|kRr1@4n4&PMp10y-y%?f47CV}!^r55UVd*2GsIZHKo74HO8J|I@VRV||{(wQ1l9KBBEXa#v-8CNVc97_bstA#cV_S8X;()+q^CxBGb(^!fQrQPpRl+)UL#mhLvb2y3LQAscr$5H^Ql_cP@ih{<RlN_&?xF8bEkN9F8xO$m5oB5!antTyPCZ-Z9LKXQ3ji9tqC;8?C2iE_9u;MToh5sv=p*q2Zy46?k?E^5-rcyz*!NvQ!k+X@%2uBKzu@?jtGT^4&K~-8#bliBc1DZnU?c=ZcX_%BU!7%YYlGriVam)m+KTMy&A`#s+Mk5zkE_)Vc7x9<)bc8ZuG198{PNEBQ`E@L9BX#%_mju3P2y>6<WgM+3OYG$;Q8M}T&S5IfJMiGGe1=!U()`Q^;81axJU}(kWjaJwoh*Xkx<LTmPz!W`_}MXC*|Ez0BHY+b9fBQ(n49o<93?mX%prVH6<c3cRX{y;0Og0e+{&vc9kzrN_s-(7os1jr003Taw-9hQBsO#<GzResn?|Wl?CUP{5D%lSn66-Ux#b868}Zwmz(=`0>}+5Gab$5$l8uF#Kv!rVUF!dEGKw@O+!nl5U4TOr+8<OB8o?Ln87P&9GYVN}rdQo6VznuP97}oeuOOulXe;ejpPkUcqbw3Po4Tw{;Of(qfe-k8K5@F?=&REZa;>Dg@m`wlFAuCt`Cnz&q8aA25I?g^d5tm6xURZa4ytv35T=}nH!K#7<R2+3U!h~vjdEg+V?jdYHM}O%c$)KZBQEL#9oTZwd>X$w7*;hXuVT0!o1hjwiHDpg@hAxFjJybBp>PHy+FMOy=xE5nhCnLiKuGDama+^Lau?p6BbJi8sl=N`Eg9Qwx8SlxI{P=(aW@c$*ao8i!RiGiLU6&%PzQWv5?QPVOsZ!TyNg$9Gt|DXhT}1v_*h5q!u@8odqtLsZ-6wa!hjhIW)i97=?uQdQZBhAO9}={*-$9aDJ-rkUWZ@b55kYD!5kE-M2+t_zqy?69k`u>m&e_x-~iA?nbi<}H%U45FMEXtT)X`Ob}5=hd6zYI(hS5{LEV%@PbxI|Kxep!=c^g{fl~UDf$Pr6CztUDyb!|XgI|8uTVciVSJU7x=mcH}B%IpGt^`&E^1m=xiu57N)fstAADf@Yf(Xw`*q2J^wJ-Xd>W;(4<<MboCpvS=m37W!R+}xRn;8$1O|QTC0pIue6+R2XPHP?wUBYVm%kW6B3?=b|DkhfWm31S4RQ=!c1;0P}+jSLFNK{mmdGn9f^^ObNaIj$^v&xl#R8EMz8lZb0`<3DmV8Q_;puqk~de{`u!x}~1Us4o*=^Imj@;W(|%G$#~_+2^zS<DND4=K6SE(RsZ65sc$DRlokNch)}{(g?tcv`f(N(HYAgE<9fmw1}S)qWN+t!iaIq@(EEqvD$22=&It%Qf^h=Dk>VR{{@PMOi75$q1RyTph%Z>EoBjss>GOrn`f{`LQ$|UyDt!Nn<2p;zV%{o2Uw9in#wES;KW!5*jE*F9*`_;;$%S8BY)9100$A=Qv6R75$C)9l3!hS&0jak`9%n`ux3W0F3n=Qf+Sf8)2l{Aj`*88s*VwW;&<{35o3Djg(3?thgg*a|vkkbnXoRlJ<9u<z*cM;1zU#6ikuXc<3`46%c)T72nJ8BN*?72DC)m@8vVp7vdVGO<e9QqS@1#-Od^6O8salL~8YbEy*s{`2RK<!kfi!2-USk@+(5yXlgKyJ;68z1baLpSQ8+C>q%L~!IIDU-aLqN+i(SL$u$C6iKXoPsfYw4S7ZJ>2nypc^~ASj1HV%vRWg!kP!c;)nfpL+bc1m=QX?EaHS+U5O;cN?gT#HINQh%}=e~haCAl9{DYtm76oG6|%pq3NPSEH^Xw$D~A`G(u{7k~6T;*al-k#p90TPDwiDew%D+8yCm=h}TCP2yd2L7I+5-7h0mqc-vQN<~8ZWEQj018M74URgLQhD+?Z0K%$<a%5tVYdv<W@^A2`7l4nYsH^0xD!i}4$o=~B<L@pnoXg;iY2S#+sZ*$r?yB)XA`VJ|Gd5$r(8kJ1Ga;z`hFn`8jf+QU@jwZ|GsW}jLJX%SRg&e!%X=xbeax0nP6%8zZDC9+lcGpd?Tc@TbB-m&d?es^R3g01gEX#b9QUe6nO;ab7J_x(2x4KxAD03!MUH__PCEj-_b!QJ&X_;-hGtS?V{N9ik`EHr^3(~#Rb77Utq!+^|y+_Z_D|6d(D1q9)u0n6byy$Y*er<od5xvQ;72b&$I}B`ylwOA*D10Oe=fIye5{FAFbWPC+thGB7bj94u`JMHYe)$*2Kmqb%QQ^3c&Rl;QDtJAiSwNB*^a)J)+ue7zpo-2JP}F0p|j?sX~RQ4aZ$pB%M}cRRA$&rJI{42YEKr_&k>V2bf{)gkHtWa1{6PURy8es1jXi^$KN%VV4#Jc0l+UX4ve#6=K}HhH^RefZRK)g+0T^;6_kkXUM9qAT&?8sy$#_55<PyAtOVK2S-iQNc>2B-ePt2Y*73usRE0GIQr{6k^AsGMU)|3>8?CLB$Qa*8Zs&iWiQ^$^8S6MPw&t^1++JwJi}Haim2|VgIrtZkC*DH+4qE=FV~e-Xwewss;f3YSHR{LB$;R~^hX+Oii{A(n&xCZ0gi5><NQ$9^9lV`<}r&Up$5!r#ZDSaJ@{3~&X6+WI2c?r6w$%pvIjKZs|B|QWTy`8XHQS&<pXUx*Ud2o2!TW^3x!-BbE^RmQ-qHO!TC)*fq&w`@(hZh$zacE5Dg7Az+X!8)L`W_!r1EKXv}*kEBTU6FlG!4M+xJd<4z!}P5>#(W2;TnB$hPvnq+cd5__<{AB!Nyf^P<CEQF5Rt-9{8#@Mp*F)9R}ucOxWa*aqY1WmrHRwQA&p9vCU(m3h8aVmm;38p^vJHgZp&{w%|q=AUe6GXtvVNq*nxL-o6J@^#~rb2V4p*H`~abl3U|D!k5LAvvF;%)h1OuVGnox#L^on@2(S}iAlQ(8PFZ;)419+X)9*2JIHC^DrnC-sKyfNb+}8BJUIYd7r96LgSZ4KIZw#&(aylR<=8Tv}da@a@%Kz6Fdo_3k#AiK0E{?ym`7eb-4-yTy`fZzizhBt1p11<{}9=neecGtk&?XcnTxJI6qbw!~#i<+4VG?=tljOO&57ISnK*&XyikVe3#{NC;9pSmJh%IALaUU=@#nS>A{*l4nn-L2{C&Kx|i1Uy3aB3ESG-r&4RCJtp!^xjX@K=YsD5#`m%nseltlaS1g-hbW?|2Te9#<Q6B{FCj_xC;-d_*>c4s1Fc@uM3GB3X155JVdrr_5H!o#lcoj<x79%#<21o(uzH`50v4X3hxw^sDoxZ&JXL)NVqKi4HR_EPZ8L~3QJesu+fsQJQ*ret)zM)`;21!exRbhOF%8zVkXxqTGX5Bw@ip&j+2YdK++ySZulI;ixby5Edi4G;j6WHz*H~_LI%slhr0sweJLsr_<4Ag)BSA<I58nTQ$wWI#yw3cI28YCUD5^&+7+1~{tXNGmXLoBZ@p@jTsYFe0T_c)YtjUMKOV#y!{~F=HPky;3Y`aT^+^^kju&aqa;rxLQa7E~6rR$yKK(L72{T!ww3sy)uDmB1Xa`n9J;v+C(zT{P!vqjv9D&VSe+?rqDvf?e)P^~PIfRtJoP*+Iz>VQ&tu`pqPOl|;?p2UP6*8$E`_tI`G|I4gyG&)Xi0@%zAQsZhuYCT0Y`?qcI;hA(4V?F~vm(t9b+(3w#fH$*&-{XU1rH6Tq2p%l?2L1}8T@pmxmQqDtnUIPi+;eV=Ap1;0_sz-I4hv!AJfBhglK+a6mQtIwwy8Qu*DKIz3bH(}KB4A8@+wgQfV9Gp@?k*3Tf|SoXCSQCX>6mHg3InadHF_i<K2JTy9)VI_7CLC|BBI>_JQ<RU{dPnh!5FG_VWLV(Iul9e@3>s@!r2a)M#heUyxiy?^bf%t+O^6fBk1x&?)WSoe$XTy8GGEpu3%|IJo{5hazQgws@@r6QBu<w}NV{;U4@gB;r*JPcT$+$n!4rqG|}4z++n2vj=)$pJoOM`K70OV5HrT=~tC(2>zKn@>Cu$Ikt%4i+{*#c{eEGpBhrMv*<5yOq08&A*^y*`T(>rR=jY={nZr4Yj9^LH1xAl(*Vu;IP57YQu2Pa1bsEbqA0}0SjnlMKQ#p<Gre@3wg4>bFrFF2KLP}7!?F99`D40~vNo_QI@?4$3}AUHfW<bQW3U!^h0Om6M;>%h-#@~-|I`qY(ZxSSh`ro@W<1f((Z4{2<NgX2{;R%1Omxd%m}sxR0<Hh^dCnB>77knXyOjGkJusP>8@BBKO{Zboy}#q>(e9|QwRgK&PU&0M{K?IVB!_ajWxbQ!Lu0Ddy(zzwqAc#uQbCGx=08YLJ{6=Wi<0>0cT$w&Z_k!A&1^9VhuQfz6PIkm;P(NPIgT%K47u(`2c+yQw9kc}jF7~>e<gREQadOAW9CR$W9Q$=3<vvU`Xl!F_r~O83OMXe)8pS8Q!>;3PjP)?_g@-dwA=762nO$N1%sQ#`77z{(C*d$%=)=m+`n}DXs7ty&z?@*?d(O`{2dA5l)>#Bw&HKLD#A;<|3ua~SmnT<+3N7p-aj&&Xm{sdV2puxOB%AeX-rNU&y}P*fT$jSh?JzQ4_>3Lq@4s<(*NF*5-a=0?L*cik*2UYCi4&p6Mj)Ef+GF(;nI|qUvi#tE&{Yp)ymsoJql8!H%d-{QaeVyLz6=(Vaax)9ltDPK_S|IG~pUbrT!mcvVVFk$;^>I2iM$xcwo`)w!c7^z3*ORxqn-hH|DVBFU+C+-OfRr5C4BosN{rF3KQ~LDRyj4OW4wMjXS2oK-y!a>jzm)&8Zrt!>4vqBhRfdnP$_YMRorlN|d71rulyiU`xtnYD(**1A|wCWd7>c+1jDr7`@c`4Cm)%@k3wyzPr;5=MlV4x{~~Z?yzt=7C1&;h6GCt;PBV>XaykUios8#@KaLo(;@sMVVb`y<BpQK_lC_=8Jfo)(imA@?H7|>M}7^nxdypvBn_>YlhIA3o7a>^V^Z1p22I9>PSgO|+ZtqQ=@(lk)v)owa~o(E5}8>d?6Hf=p3>SO+LqMP^(mUZx?XddN`kCvK$bKCWG(|f$f70UFg3XkR|D&}2zu%~LzzH?F`CNn6M0XN@W&csj8e(tP(=-p36YlpVRgV$s`HnWkC#y&VTafuHFNZzM1D(}%1&jw!EWT4)ZSDv)$B%7nL1KOQyG6%GgYV^&#)WucNM#yXYve=@!HD%_y65aHsga%Hj{%+HeHOL{nuUETX``OyW?I-e#LHljQ4n@x)^AM1nu@!n#A|-nGPnNyGq%tds$LXrAOB~y&yq*QxKPoarR3yug>mAT8DkkY@oINiP!O!@XPnXSL$DPpLcunDm%{itMe;j%kv`JQPUq9n`u^(%9aJ68=7eXOtguFc(3Z39_;y_1<uivW}2o^;Cdrsu*ol<X`g@ppqbZVJar|W+S$KLjClNVJK>bpHm20P-ZY{ml$$d0D4N4B(OAB!rMizn7W9WaUrx<H%pFy`NhI<Z(AZv>AJUv@kUnQHZNN3Vpzj_8@izb!pQ9Ea@lF8m$+7m2(%abdsUWW=yod_n8NLW_1}-nfIrwMAaKnjqkMA(zK8kb~7ztBW;$75`XM-MlQf@6XjK^cA(sM;9!Z=<AWx1k|oozt0-S{L%J>Mqrr6Lho!YDfYb14gho@xQTBRxXeir&(d6bW(?g8ry>gOFw)(>QaiY-Eh~5+Qd+*ifhx?eF$-SiJVynxU08IkZanX}(u)*;;RT+E;hD-3&UaX*d<NBJFK(<7;Z3%JHV2T~h<tk8v|GH#IiafEKD4d&rf_zLiiPud9fb*!@b}T@yk8ZtLNi=7H*{Pm6#<U>WD~7V~B76hUjm@jJYUEBcm=2IbO{+!EAh?u9O%3Ja(_K){k9S7!>nOY;?$P1O>mjzM3PmpPVe@ckG>H!enNxCr&YI+dZz(tHLAG=jTuE=gL}b}iL4VlVl!{dotU&7C`Tc{l`lJE<dv6qyC$k#P82t-_feti@RD?GTVpaT-W<p@5pk8j5l=!-y|KXEBwdoK|H{NuAhCFw%(NQDdp(WHKWSs5<Hn4wIa@7>biNQYJgSV|LL-pczR9ugVVr+82;`xkj^=+d{Ax3Tnd7qoCW`X1COfPOq)EaPlj(JIb}}!&(l}K%1C-Mk^#M)})sMR@7%)l|Gf*<5myTYH_pKW7BI(@^p;Z;Wagp(Aougko^{-bRCBS0j=fE#^JUsG5H#>Ca&4j;HiQ%!X$@{a@pjQ2tCJn%S0N^QL)yL)m%5rtY0NQ(Jb;mYsU%v?tkWIImR!77%HTweV?ZALG2>4N%NpvX!L&w>*;jpZP)L;)yzoo)m(E~@6sy9Z=$uqKZ&##6Xy=T75O$Z>>Ejtu$^vXQ;`<!<#eF)>>Q4;WB4ANBS*BfRxxdGbfNR6v!Ni3;k=zFwC;A5YfKUDWm2m)(JngD+0X)h+RtecHfnCr<L(u6pI^C?+;3S((~Y1Z@*c4tiiW2prVgD_PNu{RKIY^O93huvRp3Mv2QbqcEA}?M4zxH2VoSOYJ*G<{pyxU6N6%|Mw5WwH`~v^P;{fJTQCdLat1$jP3`*-yDNRcAl@(yO7Tgs_VQ$Rv07m_|6CdaG&QX5|ZbGh}TA}P^l#Wwe4yMh6TD<U}mT+wbG<c8J;~}{?+{9>GEs?K6>cbVdK1M^e$<Pd)#4Ktp%b{k}&;TL!;DPjl=9Ea5$1}iEmw5u$q7)eTat!=K9r)+k4@`1p>M5Ug;wPX7k8Ags*?bW~r*6W;ywlril|yp3hpC_i(2bSSDujGj`xxg%ca56BlvF!Nq3;P>Ez;TUtzpYIco){-Cq8edhR*TFyoP@Oy<ktT%OYg)vWRzvv)ij6|8)3EhLeJp0m{BXYk;jwb74)7o1h|D+5t}24l2!H>OU7G)C}X#Ab=8N8dTW1;%4_(I`o3(Q&++sH&u=ln!d`>2@{jTw1@;dAh<X?r?6JhRceVk8my-QbDL*PxOqu(ZDiu~xIG5*@)%I`G8MhBQTPc-F0?-Y(ln!0)KU$LElLj2u}xEhqFbA7GGgvb3pBTSn5LUbO-G!cSIG})-r+Fa!Z&@2j`pIxi~N9H!*%V;ywJX)R8mEkJq4X|8kuPGVko&!^)8I(BC5JGd6~?pfS~fI$NhdKDDksz(-fcCkXHjq`ssO~=*%FJ)j{XB*8re*sF5dY^rN;t6A~NA17Mzx(H>w)F#gWc6s{hdCxJi@k9e}q7wrx0*GW8375FHX&7<(mVC69E74^;yHg#K?8QONMEq1S05YTO}J#1c(TsM=?Zxcl0DL&R{G}KG&NH)`Cd({rmV%BErq8ZI!fFH!kR{~qUHb@d*VzNQ{Cx>KPz~y0CjtQJM_bIB{uloHOh5Rmf60@`O5+>%Nd)&J2Xw9T+OMV9xF=RWd^6aGBJO$hRyg($)SgB5Rq*JCMLE4}t4|@ZFSS03_jQr&*KV4*~s9c2_|C9LL`?iZaynn|{MeavXJ4Xz}-R=n^2%vq^0z1)dYQ@df0h&Pu)7BMT@QU^oCGIMNX={G{Rd6dUCz$RwHQkaH80ked!#!a|;1-LMb<gVM^~6W^4u1}<zXA&S4c-XQu??DP7jQ&8@Z&}a>j21CrM$p^<*A-3?0Qrh%Tt;j0g}kAFs7_F?P^EEm09Iz&d>2BNTeDRO_}H;?9S&(qDRFl=7L4sTxqb6YXU&MB>>csSz$CpJnM)%s2a!HeOwH88X7eId_|wtgk0d#8yd5H5p3`xYo5HqB+2c5M@7g`lL^plfoACmJZk{(6^?)NLbV9E7-PfvkoIg?sBo)(P(VBq3{+P$?<OgTYj4uoBQUYbtH2_txd*v`71j>dUKX#~112B9-ABIgG7rM8p9`2)lE-s5UTl~1d_@{D(gTP#aU~6+eX9wd*UiUfJ$N^@mV1$D0olFIu9-0Dbp9MU(xjr8u#}F_aC;!L!D1C?+nzQ&6ttgJkvD-ETS9%c3G$FX0Z@4W*fl*hAC*g@JCU0D-qOqp3B9+lZKdqVsQ`d`0RNV_5yzCwS?>MFSNSA=$IE#y58>Ljh+^Sd=2PJ6syLn)sG*n?-dQ6$vWmR`y%!A|S8DPoY^bCCeH4={(O!hlK`TBF`*0DAfi+yce=-=kUwLVjOxjXwF|4enUfRm0QXuW8QZERpNH3oeRe#-r1FR~2>zQ6bli0a5teoHRB7=8B8a3J^3v)-LlMR^|yN$l{n~l(9n9#F$6))zRb{kjLv{MLwn?P^zQzljmTcvAKS2M&^4n7rvpsCJ}b1mM=dubr&g$ziOK;mVM3Tx*GbLZj4cAeb;JLh3c|3`oN<}+L@q0$%abbJ-%&6jgcxIJdlKyQ%M^Ag`OWdbSoJp{rK1DPz19ikP6<2IfqOL5zziGCX>x2S$@pQQc+o6eo;|IXThD#~>5U_pj1yXsTn)=3xC_p;3|2@f0Uo(WEOr8^POkh5Lfa;CfKXC%%1thQun4SNL40iC^-`f)*eR#_=p+Pg`ejlC?bd`)U#vr9n&=|yTtHMJ_yT5VuObDc&y!b~9gv33LYzq01{k^KPh;t5kLA=mX}vTf0xCPh2(p>Q2*ubX4_%h^NAoE!RkL;o|#GeDp3-G17QI4ucFWfJ(Dm1@iPfH*f`hN+<rhCs4Q@UNrxA06k9*{$kt0nHL901T5;+k@udbajUKd*FddL%W?tFn%DuLMQJSSb1lm^P$j4Xi;dEvnc5V_5eCO{N~pArzK`~e2;G13Q}d9IZQ#6yG-$0G8zx=s>26(rhO%;q5uUu&iw$^>k`;z&yvd%ps*js;2Qei3wKSFW-v*GDJ^W>+_1;Pf!iX%;l%)(l2JO--ThSkV_1^!c~XQdaS9Ja7E0l*q%fX?1NuFw$*mh6!Q$RXtikHi5OM0xqGiESmy?b|F=6|KOgJY{&uY7s>#8l87h~Oqt!%1<b3~An>1hUQK^Jtcc?4$dLc2ayGKvmMt7H~oubTqesYImaHT#uzgeH5{BnJzg*X|Ew!c0LiWu<N0Sy!sMO4&qMf3US}Yri$x&3$m{`_Ta7agOUyZ{CBhJUEpFFtA$c8T#D3pgqY+Cz8>hi2c%jZlAY5^I^&dT=pW5SGRLXEyWOPWdPLPSq&8m4k$-U`9s<PDH#RO_YQY5kNVjE_a_`%D;NExDMO;9@PJ+HL?_m2hpy1Ox28H(`%IH@6|GiQnI8+i(~?h`@uAn^ic&JKyDM;cAhvg?Fsv=B_qe9yE!WSdcwf2{@~-&?h~3K%YBHxJ!>oX~S_kEw4a)TspgCzzyG~VcoR+r`#QtV#3|qYvBt#xq@b}_TxuIffs#U*J3vI=z`i@CQTQ!vagLW%?hKliHu$+(bG3pN0*UpE~IO=K}%n4d>TNNul3`G4QKwc&O5tBGZeOTPYA5m>yChZ0~rLJ6b6p5sZbUqPDmzY`B0;u+sz0YT6Z$u#Bw6mCVh|g&p&_W3G)ZxG`bOYW@8mIbtE0@xVN^o?adPuN!Zd?6KNiw)b(A$wPR0jWeQkym<b5r=;fkT_YK)}RiL{c_t2;-+AH284$8~KinbW+O{_MPv0<!Cn!23|w{j1KU(TB_5QO;THJg84LVvt4#8X($zhv7U$PQU(Zs3IIu0+z#3W<maSGSowU|pDtkZoB+YSC<je2k?tzFc5300t}nL0!uCn0qpcU3#*)U9!TH*za^{N<(7Y7dZw5R0<ZpX_sI`+kl!asbDJ63tze8*N1$AnKj=QBvl-Tmn(`KnNNB(A`TE>IrkvQA0XLFl+jg$N`_F3*(UHjfi3lbN&Vh(5@hDe%dvDXp3jjyZXv}HM6kEb)iXO-t>DkOI&-<x1&-pCf?Uz<{{g?X#zhWGNX1(ef!T^r5rW@#vt#(B-|bo$#pp^@T0Fx{PR#HKMlL)qd)D0_U&N;|Y+p0+RMAwff-)!tinjR9t$EV}Urv}Wv_rex+avq3yhX?eynb&pBW)?rvqS0Lnn(kfhGvEiWMo@xP&)Q-n1_-BBzDlp><nOtUg(3fYAw$K1~*h1pRqX+p-y*iUR^`*FLJfQUt8kd`;Ua?L9wA~fdZs6fy_UQ=;MGLxgkJ*lmZ=-F`n$nZvl~kAdlU$aQfCDWL=1-)jci>Z91T;9ehv%DBS)3f$<Bx66pncg>xNJAIVQp;z6Ze|l;EH;<!ZntG_43ZEwFsipdf6o0($gqpM~IZB%Jm{*HrsRUuH=E~+sYAMJb@+IsulR+N9?U&>wX1XFL7}NcQ2_4n&4LfW-@7HZ2SOzen^XVTIs%bq!{W7ym*<v2ft*43D7VI<fM{%K9fcyKK+2dzww!y4&jXZxD!{0v2lr-LSA)N2dLPa&vWI3T+`L9k=`v%D|io2<7U{d5!xaG(!iwk3$L6KW^5q#=J5h5%CpJQ5=G3&Z1xu<F^!6`Z~&!-T1uUguWPa7gR$4^P&8(AzmByZtm=^gqJ3GNFX9o}&wZd(It4{cBe|rXbDzefHCMIU_zW(g-ksiB+TDUO0$|PNeLRPyYc8o;2{ZRgqd*+dl!(8<CVs+9NCHo%6DEd(J6bqHAy1cbcY0MfWUxBK>hlfm5G!1Euj%AM!X(8?e{P7rciH#wyr8Xq{pL%r&@lXegcejufs?e8>C5{lQmc8jc3Y!G^R)ca4>t_v)sM)OvOBr#6KYo%f(d^dHuXE8`_%jnl+~NkaL?SME{?Jq)RY#&yRj{Gd8+ypN{hqRz$}#nNbGY0_Iq~_%Uz6}ErjPeI!<YHC@tY5NOboNEq!V%*+S9>cY584Kocq45>6In+O@E}216A|=}8}TC6&@Bw7B&9aCwD^jnwnj7VExYf+un$qbUdFQHDALY_(DIYNeKKNv0!^d8n}T@&@s&P^;!k>IN<Oup)_}y5{w?8iqo{{FM&d6>!!NjnZ9*p~ZY9A!h|+wu@muDopyHE%Q&}hGN){Qgv4*Ai$4e{@}!WOgVKsb>Nq{j|wLV1n$u&&1fnQu~JnF+-vx-*qbkxp1DsrG1`4dK!~}(gCsU?<9<EXq^Hdx=N?rcv9_?;6Pn5xgaGoFZ$ItE!!d$)A9U%~g1pL0zzX97r|JM*3@~{p-mh?VA6M7;4SG-`5{47W;m?7Ax8vWpv}UgiHhl_2PS=1l$AK&F<H`D4DSC#a?zl$~!I`WtvMH{cQulYp@UjwUegB0jq4-H9^GwRCjfyh6rEi_y1$)>BH2tu;1bqKcT|dr)Vb}hX!!A$VK`&3KzipM4>OJNsJ%kG9>{dHmovaYe(n<RyhugF2jTG6E!em$RM$SX#RL~*qti2d(RLbIf`i2M6PBqUYnAD4l_$AByAQ&wlNmJd|b;m#Ph0CusK)CjL*eE^zp&_pYo#LJh_B&iD`v$bY3Y}LH&e;p=L9DCussSDXYs|*H#Q7{n&PVq0J0<hbJ;B(HL#lo#T_CkJ#z;un&DzkkL!bpps6ZT{d%10t=Xdux37soxBo##~%W<0^p394=1kb#U+b3ZhVI(YkU6UOkyc0|K<2Uc(w|Oc}KIX~Xn&;<xTheKYJJPCmA9#M33g5okMq4sava7J}4`Dsxmasl34YZ`w$5`F#^2*mY@Pq7iq^5Tq(zVEsMeYteLM#dCZJe90Xh8F8iqhgWB{^wyDx(YSI<z`kYv0{9^4ch{X-00UDzb#uvA?Lrq;p`urpKJeLrOj$)cwY3+W|Q$LJ!vi17zYj%E9gE0f@6YyhdBh*HekTk7kneN_bl*JPfSTn_FOgf210E?nLd2AvOGKf)2-@(L)$*3k}X50(*T8*t~^e@%sZjCm~nP=~Xn(BOTT-k{9x6?T_R)L4jH0d?pTERUE^$bIv8Lh8N>!N1zZimpvp^sH<QUY}Q<pTv~>l;%82)>}SfTx!OSK=0WgjbKa#nyTcTOt@0~!onC=BTCOp>aQ;$6Ju?W@QUU1V()jl=Z58q%pw&|_=>(qDRbTR3J}7fORrb?2wX_R-L4EOX={a*DRFUrCuYkDA0&DlCywr!Tz}|=9a8!-zbds;H4VoTxLRhH9d=<L+AV0y?Ll4PT+D~yS8ST3v06akdT!2-ns3skEn~}6LcrTO@%BwOqc{J^IGl?qMdo`;sg0rh*e4{;NtB9Y`40Q_F2~G+D`X+^KW}?k}u`%p~&}B0s^qJofCp~R~o?WAYKDjzB^MF<h1+C0l(^Wh^zkS>*t}{FtT7t#8L@D?H?5iA*SU*uU+D7M{x5V_Ztr9=t_xN#8#}g1N%a@PSXGAI31T8vGxp_j{^zYGbO5NVRq1TfRI=y@&0N{U_w6ZZ6(op5I8Gbut>FiFup}2d20K=4|p8*SXR)r3%qge^@^di8=3%6R?#AzbUd@UNCtbSj01oG=V1u$fhHVd)<v)=<Y_frT$cBVE0s{<w0Ea+^9`)Dg0C#~o!?JyiM#E%qS8y2JEr4}&Ko2eoDjF#V%Hc)R3E%_3tP~4Rcgl1Zd;${mQ=@{G<qP~lcZ>w*hC<nZt0jrxWY^G?-jLtZ^L6`y(fG(2&awJ|cT7AKiP}7&&>3R+F@1x@t?|pi=wv$hRRyWZ1yUO+jwXM&4%EJ2r%|F$e_ihjm(}Ld5ar`Ze>dz=E09!u@m4X2u^_0{B?!q5|Z$|UMe6=!(4v(TZSE4Etb!NFCUh~tVqPF-om6I>{x$|7^ZC6h>HM}46g+d3p2Y<yM+!omw6ht<*i6j4jD_sbq%+y<VZ;6!#cjN8@bQk++h^)!YyJIA^{_IHf)=o<u$s2rxp9LGfE6jdJjAe_2J`YH(ZQ4H^^)Kh@sMT}~UO_a<>**7@-`C~lw~=(~TbI1>2ZBKPhe4p6JomNWs}F8{r3UA(!s*g<#Tn#?qkJ4>RTD)g>ZVuf^ivmKheGHcv}2jCO;<Ex|C4!NU!LLLESEYV3pj7n5N&1M5C2U8f?fw}=r~9#H*Vg*ci*vV!uh!Iq$vPB0Fv#eMoe8yq_F@qd>5y>J)1Fr9*G(>c~dQ{CnyWI4=k)^SnIahaZfNsCvE^st%{5ZYdh4o(H<<PgBMkO1q^Y}Y}Mc5G%@R5E=R9(t?5a5C+*ku&g0cHCHW$NRy}Shy&Qrz=`*n7g{ZNn0SJ&9&(#7>TYsxr#unNGskk+W)a<~(a_}S!XglOWMV>&l)Vv<6#&&!Ve*DHv^Cg2{L8gJ)Q9KWZ=G(mANc?Ptx(8O4t}s2RfP`EByBq@)?sWe{FUWu0WTV{f-ZpL7HC2JuVg-m9pyGT}H!YntDP*V&V)XvoX74$#ds{RE><y*$8X}A`1YgY$zKY1=(gW@ebwXT(va3Z?08+;Mu_HpFc09uvev6;uLQp5q1~~*z+*-30bOG?@64vX7TWdBF4B1WBYnY0?mHZRf?&g|}4N`pDaBm>5(b6F0cE`q~$tT->0ZSvb0|A0L4}_5E#XI?Zjfbw$W_N9Y0-g$T%BN$Mp3pd3<D97|B0TaAm&j1fmTAN{xJ|6S^y{B=M^PH*BD)e@l{R|XuI{KVQ)?=M&CeakGt!839kr;wkXBTn-Ac4ZQr`Ih_PT{O^Lz81vs%IZ5BrfIMkf3ZV&oqmjaloxrTlyVd!esL;1hO@J^QbWCdwUsH&W-H9-imC`CGA&`wp?-=e>M*hx-Z0tJ9yInlw83ojZ7D;%}Z#k#{^@oCBHNa{sJjhB7$EytlM_^D-FptAMxH;ooC^H)sABmgQAoi}_kN*q$DuPT<gTYH1YEE+~hnF7KnN`1k(c%_6C&uOjb@+?8kXOWAWiEcEyfcz-~HBkqO<|A`@a&Rf5wyS#Vq{0Z=@*W`}Dlv590YpmfIQ8hUKOJ1%X$dk7Qm!LV5^8tQ4kx<FwT$1YZz%yUC6zR^?(GKM^)ZAtX?V&1AlB0eZT|tU8b=7@8gfj3_bKEHcJFC9tF$EJVs5EIR{<Gc+$l1C7L(uA<A5WC~;-9B0_g@&G=gj*pm1Vk<%H*Y`f3y1pBkB2DNq72=kw{Y2e=bD}<Z>bGhW%JByh$z^hC5f`Km4F5_eyw*+vs3)KnJ~lp#y+FrGv1>-hcARo|`l5#+@5HJ^1S8vP!#+lx~8WinHV`a$E+_EG_CJY^b-+PZ|g%^Ruj+4StqYsA`a9l`Tjr0R6cM-UW3WpXAN<i_kE0gea?Dbo&qHpHUk3*nbo<O2*A!$T|ak9sNW4`m1-$t9u9NM#pbKw~smRU%q3Mch8?EP4_Q7!gC+`Ee$TXg9d#Fb!XlhAXLXcJ3Jpk{pJpynedyZQ^Xxl_Y;i%awZsMaO1;n{LNrUO8ozYbTd#$mp{7&(p2H!7^3Hn{mmXb-W_`^>zD3#2N$J9K;8Kz?xq<&JLpGlAd1Y?`qe<MYSeEcAn`=`l}l<(M&(ay#ZaU_YCyc%G(J=|X(<h0jT_$_rGTcK`s~cqj=MNp+(tZ{ny6L|CaA3v{*JUP3U>?sks$iJ9vS5o`qOe{yZiTy!E+n^R`Be+llApg#eXWn3pdRA+Z#^4<A#Fd{yVZdDB8&Z8*h-7VlLqe0RLia-^U$P%&u2znl9h*_uP}~@RLuv;vo7z7`df1&U^n+%pftKXg}@4xt~W!4LGp-0IBzOQ~LNl)Px4<+by2v;o{c}4UjD9f5yBFH(CF{2Ly~U;17P1Xwu&i?WZVn0dyvL2KT}ql1EFt;WR&?WPXSi>-$<on7EQ;S=1XR@BHA-Tm|=StX0Bt-y+xzaeJJgx%`zT@if;RY#ij?R^+AB9=ubA=TQlW=i#?r08ttwUxEr!8R+KXN{2;tp9j!W+5@AjMr~X9Ss+QS??mxj?J52}eXCW?B7}}<Hvx$i_26+lo!{cMd_>+ts_iHaQc2!M4M1HF@i(-Vhj*HoD`8S<qcyBF*3>kuO=~;Xw8Hc|m=<=9X<=GYC!T6wxAROZJC|qR?>XjaJIlU$v!Z{HBW~v2LFw!0p!9V@Q2P3EQ2N>@D1GfFcue1BhI4`nsBSUgQqkWMvakH5n>GDQq^5tnS)w(V-?;nbB`R|1X20OhDC)PDV%(jge)GD+^bG^242zpr#Ny!FzDjkgra#_o!5i#qtvr($Ym~M_mhv~Sw;61u@^B?SODXDOW-$A&MV?H;KGjTZ*4Oet2wc#b|DlqJg6re7E2Vs%r9A=SG|LIw7S!}_##7hY)uy<A7ZuU@yv9;E1LNTyF3qW>j-TtZ&*aO%FOk3=8?a@YjWmf#!{ew2L~kb{W-}6O?(k`V#3Ut&+%T-$@dEXscUR4I3PRzKyjz$?Xsle`Pw)aK(wqD)b>Uu=od?@%5E(zx6A*<hd8O9=&!yxbVR^lAUY<)6xoZFRImSU7L^zS&60Qb|nlym$Ic4RKs4Pa;iodB!5pDww)D;DfRp1SfYGdSOCw2lIrkJ3>|2wl%%W-ORCXI2{Q;)z&jgCTe0LvazfxcR+{<5eC>H$A<&z%PR`>9{xKP_y63f|?4A9Cm|YeCG*?HcGUPX)I;fm<Hd0{@iqXqp3&`;v;}m737kC#XVe1-2ZliIcJV%D$Jhz(1?|sb-|ze$9vKo%LG@RKnl2v@@GzFTCV88p=&gwV}#L2)cc=5}dY1BP>I;pkyn=$UA|<VvF)}Urm`<1?k&^rvN&vq&8fiCV+=KLROc6&i$0v^F~h3FK|_AjIC=PycF<ZE#fcE34B&t*eua<y7G|XWw|lOY3hsg>~`pje50Bc#0I#2Kl9Q!y@tMo@NI2#uq1fZjwEkQfs`v4ysxI37Wt>8E8LXU;g=7%p+>7ZXl>sxeo5)9lD>NWp~+;vlPvMp0n2?0mP;8F`KK`BfJEBRaemHx=!b$$dKzOk)2npM$QWDmecVG{Dkz%IUZk<M0yZmsLN2|W9Qy>#1z3wW7`3)WOT*pGHo2u-PO~`+jkZt+_MG<E?`_M=EfaG2#r@~JZjg{2sS20naBSy#&d)V?B*-`k?C)_k8VJd`kHaB_tI#&O2pn_)kJ<lAasPJ6BeETZ;_&ooR(qGwH)fpw8HTWkqK-x_QO@SqKqUv!Ro3*i-FV)1NaE@mTdNL|5sg)wwL6w6B5HMdgr6=@&q!w5Wk(YiI65e%8vV<O@(z;V+qAsj<P7^+B#}LSBY9BZpH&O|XL52oUTSmw$_wWUZQS13RHV;on#RlpGM=_m@`>XmOs)Y*9wd32K?|kzrTU7h*Z7bcDCHFW=7km2=(gI+C#VhOrGu$b`33*lN{Bu+`brgdvt1zt4s_T&O{a{$MJ%zNR_72G_6z>AQ1u|8qa;k4ols*lXfR}JKbW4gf@J2kTE4$Pb4%s`?#!{LK>8WLOh3~eO=T7la#=xM6`@VAQ!Buo{@C1?`8mlY;IVv?H#rI$IOC+E$?o$D{qvcT>S;>i2X4Ni*<J?6ouO^!e#%IhxwuA#+o@1(8#H!m0qxrM<{P<G%rp;@9tLR8SG#^d$G6e+J9%BqWS+~{c#-`Mu;N}?V;l_plc2H5b;a8C^kwDkz`4&#V-yJW*ZDj|b^Y55{g+7$(;l<h{J~@mDf!So=W%zO)+tg_H`P+QycFrob>GvLM-emxC?++3%R3-Srr32hM)b}ZztF#o5g3`xo`KDBkM?g8J7W_}hIhbS>FHjqeRp1=xV)2At&Rv@%F~Ts2B4ne=ST4xp0BSNE8=E!AM-~M5;{6#X90*c)r`#qEn*K($Q26n^Ih|4p?_9zp)blKw07|+zZse7Z(__~?dtTlzEQC?<>#gt<{=R3Xf+DPY4VvUf=m!xQpj6Rck4ZEF_kiQRW8WA7%lei#}g<{GS75d#;ch#TMI3EL)^C1tS8AR8|fGOr|>d*uY=?|!%qK}huIVSuJ{ePi8RmC%<|?YmR6WXpzYcrZ2~~wxnQHGAMuO+AJ)R#GWG`N)^(M7;;Y)ZZJR2HS+FBtpnEmBcPwS(=QLSe46Nm#>>V1R7ESiE@?LGp%LV{!z@vkr|CjhI&Ez^-^dIH?;7O8STfoYvbbd8;2P&xHvo;{gX4GP_Gzds#1e+XIWIjW?y-ALnfXw046=UfZyx+M4^~@a<{O5J{%iHbk1v^IDzgNRi5Hk96S_UgIHw42oTDaXuEve%mw<COz-{Hr3sirwpQ|n9K9PyPnUyOnH`964;#8vy66#Pd!)}5t|2;woX*MfbTtQvQe(pYDpmX_K|iy$8c`Y+G*Xq)qcL|6kn_^m)hO?)&NgRj1e@lV`-=ZVS9cXvqW8VUgF1G$SWT|JP{dZXzPewBV>N3zQ*d#(zP`;s=<4Q?eX4Yslb1^<m)S^c95&WW?jfEpR;fqFRjDrZpe-&kuDPPi3Km81`hSPLgT*J8r<{W$N0Lz%s2JSl6L13}!LM`0~jL*H-Yz5E`};t+2YcNB$#y*hyM+fp@Hfi<a#CfUo~nqVp0D}&C|dXSg-GQ{TzApOj=6MFc#5}DL!#&Evru|>_z0)LYtP&JogB6d4eDWb6`5U$BX?dMQ$PiRPYo&tepfkm1d<G5dQVfOG;XxahVJ;*Qem;M!N{6;8{tEceq*q|XtRX{es$bXsw=h0f^-!SM{wucJCV$K>Un~6|^jkMBCvR&Tf4(1;F4IpYIKhka|av?5kp9{Qc<!FvQV6t&132BSz0DEmF@X-iv!mrs)yh1A+)8e}65OyUs?e&cMJ3{7T^FAd>sS*7o38Y+$HrO>2@_ah=rI+&L5JO_G^QpEu90jTJdeHny+R!ZL%t4aTSb7=)s%`K(!oe`;TGJdDb~{IT;_!-;eoOp<=@^pw!x!u{soZv)u%V{8bZ?OON~CkbTf{d2@2>FI&|mYowSCw~c5QDn8K(bBKMCNB3F|DVgDcu^Fn!^u3PDZki+;aklT5p!)K@Ye2xGM$48f&*j^5__{Zmsi_Xqc?&SfOk6F##mb>rWVPAf{DJ?IH7@~^B7=suFyvsra2*scn7$7&{R2QBi?=w_zRjYQ`<nrLG{xXbxrEOu!v5SF&I@p6r6DxJ<vd-I%W==%{&DX75;Tmh<h9Uld!SD?X~1tI>SBH9@?l{PE-f~n5L*r33_hqF`Re<QoWZU;Oqf$4t~6!=>|_1BEh0{>)Q4LO%iV8<^iLM^Ncv%12d_Z7^A-z@GQ6~q^`^Ex<O%cbmW=Li3DNYklpyxZ9Se6zTJrS~enuI+ppoL1OxTrE4Rw~Gl**W&&xZXRHlUMdhD1t^qk;4RiqZ$0SfySGC(1iRSjJVcuBXe!rOc@46W63XUSyI!g&WmF^W1p5O>`g2%zRp?pGml8bmfC}q$x_U=#;`P`Wo?q0jDXvcQkhUrc&AT~9eUB-H_WA>Giuj*@De50}`)N|t4@H^UiRN><r0M8=K7jqtP5FT~CQ)lxtBr%UY0XqMz;bj>00ybDbd*w)M7!kzFprv^ME>BULN?qP30*f3gRyrEZm2WRiIe^*p#`C3&gi6l{`!aidT@zt9KT1_eOlO`AuO|E(#GmAG*pI?0UxZhKk*URT~5*kmYhGwP0f={Uy9Z)J+Rc0me?D?T?K+CC7lBtT1^k}qcHi78`mvsM)^yz@2ZwGrx1rmXogn~3((r{qn5P!);++4PPfGMd_fDofnVHWCfvV1QA^<O2|J+<`dr+=uCg2XF{$3LFz@V0(Kf;@=5f={3^G7idi1x?i<i_}qrU%>{D5&4FO-qpx2(WO+Wa4es@N2~fndM!{2Kn~u#~QJY3&F5^Ff%<qoseHbn(D{Q{G&5r@ybKO)5_RqvU3M=L)|Z(Fm&g=4?q*I;cY&PW^Qv>HUe=Z|(PX6eoiu&jDRAkQXVqD66&nQEa&c4})kMqqVN$CR_u<bRRTSX1h&Ez4Y%*IJQ>mKQZI4fs;S@)r>X5hCQ(Bob*=93PNXY&GG}kQME~}x!1+jb<>3N!7e{y28UM06@>^aq%MJ-^0F1Hh3vMK8RqXKJx|@siTKDL7A~zTxrp7(x$S<xm5AL1^Z9eyVzN+S%EIGm5i~MHxw?Z$LHi>x!s`NWJj}6_8?=)fV5}gpQ#oD_yZ?Zum5VvF2}Zz9HG;z>M8(Z14?k*;^8vuYW&lggC12Aw5wxvb0u2830PuSu^bgTaC=PJ|i4U>__fJS$sc2QdV&4rD@s-%dUl8wAt7UcoBx?e(CFGsj*~jPP^@nz+yv9=k1a1$X;gS|;TIn39`x(Jo`Ie}&16sqa7n~!l=q}rL?1BE5RMsYUp&c!tMd&Kn12WL$Na_o-YY|CRU^+;TVzk<1cSp&~u#ZMa#eRnHtUir$CATmirty55Uggs~n2!VDlu25tU1%obcG4DkS5i+Z1fY8#utRZB@p9+5#?e-VQd2sZx<&0*u=Ae7Z{N}qH>F%NbxxvRsGmZGei1u6wAb#y&`vw2Y$a!wDJ67iQ<&1`k|`lQ{X%Wc7op5I3-v2Fm{aI|tM5T`D%&Wxf^4&C5L#v$I}PRUn}zxi>4}qlo7uVHCP>zeS`q%6x{HOvlZv@HHL$!yitT&(h5G7gC$22s4v3CO1u9sMpisXU@3+Upu4q4soHwFk{A)96q5dYnwju1A)m{MfzJIT4qger|JHv78dglkbF_cn_VKdT=lT-&YDrsm?sDDn%5~;2?U7xusDAb?g&9TdL9Qn1eL?VD0@iEPL%4<g9sy1rmE)BZrETTiOc0K{pIin8ylKT4WHPk`hrMOBvY_H?1yaL8n3V_wwFc#iW7%4%hBO1)9CO&0N!<M=mX}6tC!%<Q;*^$2ka{3C$=_~xZkCU`}o)3gO@)c^QK=ozLpODZtQ&GCd`NaIp-64-=<J1*=n7_~#&0Ez;Rvnt4Yyjk*p&C?PJ8o3ZnMxpfdT*Q~j?T-R&+b>W60eNcmiJMMpm6^%W-@{k`J(iI$6h?8nc?Jpq24R9t?|%$x(+R|CQ|Mx!f3ZWoNz8ZSfsN&fY$OWv`X#Wv04IADKH8f!hEf$%>|E2?{Y1Jb{b&CqhwUll~@HuG$4I`jo56`*TGaIz<7I#FY#r19BQhK)+#BNN>^JTyu$(P?h1qY9%^ec@lX6CPk_1I07&z-*abyN7r?Ep=4cH6tUizj)FC~eA7P`pVZ=p+`Ass7I3B=&wg+bJLOix03_ZVaf0cv|`~^wOrWy8;-0#VWEwKO<oSX{yN7H*c`Ei=WAM5*j?06k%H&sAe{04PtoSIkw>4<bgLssc@0is~VT@K!db45E>O18wckZ&rtRyRObb@huqG8Dl14B*$n*t#x7I5pi@wWHZ&?gPVXxLDA94Yuk;dLg6mz`f>x3pJ25+@4mTF^F6H97evAsE3B{W&thF2|___^yQ1Sct0i6S8T7<cPMTT{#vT-E5YSbq>p9J;WV^$Rma89R6a>#uvFQx=$mk#HM&o|b+5(;h`cnGwTp&z-vIi)xfKuHl-k&iFR>ir+!86$3>q{{$C(qrs2~1LBMv+8&MSW5P?98)WVAOp?evZFpdldCoC3OsqiBQ1JN50&cAE4S)&2?H)kxp4ShdT&W}e#`V;V%u@IzlMh8L195ajbV@K?<dWSd337BjRdS$*F{9(vEmjA6S1j_IOai)%bBVP|1KZD*V(u7th*?|#R>aegXuKvN$D`90(BJn<fS**>98iuGE5{}B}f3D?jHSwX06<dr4CO{!^FtsA$0Ro$1-s=khzvpiA+m+k!PVJ59G!^{T;$kGnCP0jRB*PA$c-0i2`csM2^i=n)3w5~x*U4!O<2X?Z?G$7|f8~vNRHPpSBNZmL@1@sLQE}sXOYNqeY@ia6r2vWAY60>l8aTq<}DrJX2?mVmOFI2feJ-d*-q5AgB9nW5&C3sImYDsggH+L4>ce0)AWJb64ZD;;=r~dpX|Ck!;?<_XS2+>D-lQax{-F|JquvXu%DJ5YA0-+XWvYGty+Cr5s>FrTXq<%(~+GgOO6<YJ7bgdm3Yr&{|R16WhCZ9ec1LSuO0co7q9#H-otEDk*AitjyEukH}v`dP8+Mk<uR$GT&qgE1Cq%gqw2-PjS0vWztWw^K?KY<KCQUGJ>EDteVwTOMZ%I`-4uWx<o3t9fGpHG-u$CQp5N{<$-+98O}?YHr$^lnZLS>jQQM5zP*gfLCK*WW?&A$WIY!1tvDsNNL8`4YpFYjbGmYz%EuG3s;eSQVp3eFF_re9K~z&`ElqPTfbeb}1194N;+BFE3y(MFJn!Ip>1{stCQ-gbJ#fl-4xa`A4w{c_XCMuHePiqcv3iB=-1xu{YZJPWY@wmZFViuA`MY*)`iB9*}o3U8UTBX>S7;e4vRMeN@IhqE0$#bFvulcpA<~4ZPTt>f`fJEfy7&agmm5N#thjrrQ~?yC+BRx6pT$`E{zKbURDiT<;E4{ijq1aJd=gCUv>n@ONJrd)0YVLaqt5Q<E>|=kWz;ea-{4z!=t_GlcsFqJF9xyH*{!5_#Jlh;V&jp}bRo-vZ8mN5x8Zjrz+bHsEP|<a%5tVXyRNn&tq$h8;PfFrdA<Vcra$RV9!tYgH&j@-#vEn9_LlRwl~(0Qg0IJaBJ|AFYOlNF?9-&7FtZYMjP7<hyz7U`WS&TI&7=Hfax)0)UCaW|pTtwB2bXUbB|r;;l#*CKyMwR72+#Jgy*s_glP+vvGsavufm=#;qh~wJK>FCRG!lx;HIx1{nzeEeH*#6rh33+#5iAIL&h2mENyc`F>xB7Sry&FR^3$i7jBpIEC#<C%F*^%6E1)eQR0^{<kAT*UY%k9>0;_y(Tln_Dp?&$32=cR~#%^KrKsAuz9e`O`yj+*@j+Wo#hf626QqBB$E}xYe|&=D(4!OS=xq)@w|i|;_BS0;E|w`-bdrxO~_d!&B(>_bEEvWr#3v)+{y2wbasVTaybPtoB>)B{Hm{mO$|*@nMggb8IC$U`-3~XDi-Jw{5}z9PuC=!Z2_@-bgKdVG@olU?C=`L19{Bj^9r_F!r1Gs!Q(fA-=~23r>irzjBgG2mGtFA+sqPME@G1JYPj}HjE<M`^SvZC-c!0<9fE55f*LF6ff2O`ViWTz4a7xIW2e7&0vUHy@BH?F@V5nxCSTR)FocLS`GcT)7Sgo8l4UulNDI_9#&0O6zxU!++*<wnfY-%}?cEhER>-|>L&wvksc!Tj{>_9l3g3!Sj{-E`#QU_xUk_@idQ4omqrknx`7_||(^^G8;#L)XZieX%$@6u-{P$>BmPWf30{3%&=*o3eit0!UH~x@U@dho8T&obDY+|tpzfJoJ?|p5OvX|@fR$ivzl@~OQKZP~wX*>ze9nj>n<j$kFo-hcqaE*4~UGqmzz=)>a&4}a?QEo?XvyNytX!avssga8pe{Vz>{dzt31>OS@yAAfuACF!u>dTuCl-PYUwD_%xdi^%2s4wnU)Q4RQBGcJ|$TWFw_u#AhZ+)e2ak%{~zoLG$Gf$_`0RJBuM0pxYyBKvP4S=<{R6CRmP?go_W<`Cxljc`9lR-b=OoXDWq1jZ;g?CLl{(+Bi70%3$stObwkz}Iygo)Is&I3>{b=2}GhV?8ZAx!;F%;XA=Yd#8M7AIk3WZ_2kH12nWY69mq&~%Vj6(IG5Nz~p*fcgY?vGQsk%R8VRcZ;izkK;Ru^WJ9@rYB8JP!l?@*TQsRX<1$fCOb&iw?CjO+Jkj#sU#PIZtgc0rzKi*;{&+_`jYl)hqA@`!m~b9fIDz{{*=Fm>RLh7^kqZy^-UB(0X=8+_kkN*O;XT6`gG91vrv3H%%Gs}Y8SxVRMbL>=xa;(GOro>zu#!z@mGv?3U{jfp||3{dg4*;B5#9M#yqVa&JWa5FUS?On*^xTIHtUWoc$8R|KgSKoavr+%FuLlzv~Bm7ku?)@RbzW=k-qUIs36j#!vA;&MbDSCRo-{n`MS(+8qHrI|$AG!>u*x$}2I}MS%^sn%7`W-qJP61bu&==4txJ0ezLlWEuwc`{Xx{iSvPD;#um$E%e1{cQ_^{&#HauVY<isfGw%2jYsMN(}+J><Y2-7uez%Xv8sx~d!MuK+_;&PSUwCx>A--Mh%<uBgBtYbBqf$9{SA{&;swc^h<Zq5vJj>p$sS~AW*qJ`U^)3RHWC^1P)JB4B!gm3D$@^=SWrDA_ny_azH@Bk97gU8_nz=+&b{Z(UTdGV&f06Oy}rHhFavm&Mff%2c$AaRWwm^^-I=WW`8p{L&7!21Ml!ei^SDV>kalh4jjNOFY*j;-zh3@fS3K^taHjRRw}7_pOjH5A0^-=ihFphCD;$nz<WPPvOE7u5xgeOAm#<@9Qs>4N+<rFJEh1KC#lDOML&2s0g`1rJ)pRUS+Uz-RBw-e;i<yNmi}Zdhw`6kOd*x0oM2RIvaJDN!T~5cSYkDBH6bvXWbXw!1Ef*SK;upiBHqaz%C^#nH<J}u(^m`MWacw;Htht{p@YDr=8gJ)1xaBSQTSxCozhA=ea5v8c+$4MCwfXh!Mp5KdPWIrp7s^(?30HM?ocCi=+3rn<+c$F)jNHfb$DYE&dsA~Th`vrq7ti9lbS-1d9PN@%VR$>V2255-BVy5xi-TE{wXYIB|B<;(KDYbqcUT)9WHO0D%0?4ul|Re_K|WY&R$u|y95TO%Y5yuGDqu&qO=U;ZAfNNc%hwja`usTWY*JnBj;jl7dNuPR;9@w*g^h8cWl0sOZ!$H$&0GnF*vBH$0r98<m7|e!Pt?p~{1ys&UnJ;!B<MN_dTuD_%rRFXqRww8WbcP4>%-^R7kzd0aJmo^Pne(GqUG(f4&+XN%+XAzW9mifO01_2dZSLu^(Dsh!CT%h;eBG_2f&Zkd7OaXH7B@5S*_J-h}6op;Ngu|#ls6R=hH6Of^|7Rm1fO&#0=#JPs;?8o|ep>@rXIsT()Ks7e9Rx&R><(!#84j7<xSM(l2;C@0814=<y^*aJDx=T~5WQvubDNRaMaOuFRD*d>93Hr&zxQ^?1A7=dYmnG+A^0he@>>iwRbr*B#~qIf5wq3_?cy)Na3)2@cpJBj$1Qitge_2WI(_6ii1j5fwj#llc;pX^4;uTg{^~C_7iLSqf8qgq$CjPt5D3iDD5p<69;ZkCD@i0^)b@p)^6ronEc44p9@)4ACSBh_7VT6YRuaQ?6+hCY5t*%U|03%F=fJrlbn=#@}rM-^(hPQiNx6z~^HFsw;NmR!W%J-gAhz@@yeAB7d8A3G%;HhRqgOuZN?ax_Pq!_GgU(Oy#m{g>SaDdzL0_ZlJwXI0SR5;t=R|%`AJs10SWPFc9{ZAUOVlr+n<tvAnNCXS{S8Gt>sp_h<!i^&`F-JM8*}#}u0d<^t5_x6n&i2}ieOid%l2SM_~(Eai7X?`rkv3%i^Z()~QyU?m4V4zceKG5A-(?;mRsq_oO1Sx;!si#$79H$+EGqg*t*<*Zp80Ye_4{F<p_hr#~<^lSt1Mcw3Z8FZ}KG@9kOZsdO~Vl(jp^B9wf-Rz9s8P+)zZ;p~1zq1{lm_K<=ho1OznJdBzJnZJ29F$QxD&OFGR8HcvF7|kT<yW&1nzj>Kdq8&O_wN0v<*o?)zTQ4$+wEq8-}_9DZ3_yvO|Rj;_XmCYSvE==?r#iwg8$mt7d&{@!9n3}lzlSTMj@WF%<o`TJx_fYilCwM34RYD<dXoQe*u7030("

_CHARSET = ([chr(c) for c in range(32, 127)]
            + [c for c in ("‘’“”–—…•·€£"
                           "àâäæçèéêëîïñôöøùûüÿ"
                           "ÀÂÄÆÇÈÉÊËÎÏÑÔÖØÙÛÜŸ"
                           "ğşłőřß×±") if c != " "])


def _load_fonts():
    raw = zlib.decompress(base64.b85decode(FONT_B85.encode("ascii")))
    faces = {}
    p = 0
    nfaces = raw[p]
    p += 1
    for _ in range(nfaces):
        nlen = raw[p]
        p += 1
        name = raw[p:p + nlen].decode("ascii")
        p += nlen
        dlen = struct.unpack_from(">I", raw, p)[0]
        p += 4
        data = raw[p:p + dlen]
        p += dlen
        upem, count = struct.unpack_from(">HH", data, 0)
        q = 4
        glyphs = {}
        for ch in _CHARSET:
            adv = struct.unpack_from(">H", data, q)[0]
            q += 2
            ncont = data[q]
            q += 1
            if adv == 0 and ncont == 0:
                glyphs[ch] = (0, [])
                continue
            contours = []
            for _c in range(ncont):
                npts = struct.unpack_from(">H", data, q)[0]
                q += 2
                pts = []
                x = y = 0
                for _i in range(npts):
                    dx, dy = struct.unpack_from(">hh", data, q)
                    q += 4
                    x += dx
                    y += dy
                    pts.append([x, y, 0])
                nflag = (npts + 7) // 8
                for i in range(npts):
                    if data[q + i // 8] & (1 << (i % 8)):
                        pts[i][2] = 1
                q += nflag
                contours.append([(px, py, bool(on)) for px, py, on in pts])
            glyphs[ch] = (adv, contours)
        faces[name] = (upem, glyphs)
    return faces


FONTS = _load_fonts()
SERIF_B = "SERIF_B"
SANS = "SANS"
SANS_B = "SANS_B"

W = 4096
PAPER = (246, 243, 234)
INK = (26, 25, 23)
RED = (176, 32, 38)
GRAY = (110, 104, 94)
FAINT = (228, 222, 206)
BLUE = (40, 76, 124)
SKY = (172, 198, 224)
TEAL = (34, 108, 100)
GOLD = (198, 148, 44)
GREEN = (80, 118, 56)
SMOKE = (150, 146, 138)
WHITE = (252, 251, 246)

_glyph_cache = {}
_layout_log = []


def _flatten(contours, scale):
    polys = []
    for contour in contours:
        pts = [(x * scale, -y * scale, on) for (x, y, on) in contour]
        if not pts:
            continue
        if pts[0][2]:
            start = pts[0]
            seq = pts[1:] + [pts[0]]
        elif pts[-1][2]:
            start = pts[-1]
            seq = pts[:-1]
        else:
            start = ((pts[-1][0] + pts[0][0]) / 2.0,
                     (pts[-1][1] + pts[0][1]) / 2.0, True)
            seq = list(pts)
        poly = [start]
        cur = start
        ctrl = None
        for p in seq:
            if p[2]:
                if ctrl is not None:
                    _quad(poly, cur, ctrl, p)
                    ctrl = None
                else:
                    poly.append(p)
                cur = p
            else:
                if ctrl is not None:
                    mid = ((ctrl[0] + p[0]) / 2.0, (ctrl[1] + p[1]) / 2.0, True)
                    _quad(poly, cur, ctrl, mid)
                    cur = mid
                ctrl = p
        if ctrl is not None:
            _quad(poly, cur, ctrl, start)
        if len(poly) >= 3:
            polys.append([(px, py) for (px, py, _o) in poly])
    return polys


def _quad(poly, a, c, b):
    d = max(abs(c[0] - a[0]) + abs(c[1] - a[1]),
            abs(b[0] - c[0]) + abs(b[1] - c[1]))
    n = max(2, min(20, int(d / 9.0) + 2))
    for i in range(1, n + 1):
        t = i / n
        u = 1.0 - t
        x = u * u * a[0] + 2 * u * t * c[0] + t * t * b[0]
        y = u * u * a[1] + 2 * u * t * c[1] + t * t * b[1]
        poly.append((x, y, True))


def _spans(polys):
    edges = []
    miny = None
    maxy = None
    for poly in polys:
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            if y1 != y2:
                edges.append((x1, y1, x2, y2))
                lo = min(y1, y2)
                hi = max(y1, y2)
                miny = lo if miny is None else min(miny, lo)
                maxy = hi if maxy is None else max(maxy, hi)
    if miny is None:
        return [], 0
    y0 = int(math.floor(miny))
    y1 = int(math.ceil(maxy))
    spans = []
    for yi in range(y0, y1):
        yc = yi + 0.5
        cross = []
        for (x1, ya, x2, yb) in edges:
            if (ya <= yc < yb) or (yb <= yc < ya):
                x = x1 + (yc - ya) * (x2 - x1) / (yb - ya)
                cross.append((x, 1 if yb > ya else -1))
        if not cross:
            continue
        cross.sort()
        wind = 0
        start = None
        for (x, d) in cross:
            prev = wind
            wind += d
            if prev == 0 and wind != 0:
                start = x
            elif wind == 0 and prev != 0:
                a = int(math.floor(start + 0.5))
                b = int(math.floor(x + 0.5))
                if b > a:
                    spans.append((yi, a, b))
    return spans, y0


def _glyph(face, ch, size):
    key = (face, ch, size)
    hit = _glyph_cache.get(key)
    if hit is not None:
        return hit
    upem, glyphs = FONTS[face]
    adv, contours = glyphs.get(ch, (0, []))
    scale = size / upem
    spans, y0 = _spans(_flatten(contours, scale))
    # _spans returns rows in absolute glyph space (starting at y0);
    # normalise them to the glyph origin so callers add y0 exactly once.
    spans = [(yi - y0, a, b) for (yi, a, b) in spans]
    out = (spans, y0, adv * scale)
    _glyph_cache[key] = out
    return out


def text_width(s, face, size, track=0.0):
    if not s:
        return 0.0
    upem, glyphs = FONTS[face]
    total = 0.0
    for ch in s:
        total += glyphs.get(ch, (0, []))[0]
    return total * size / upem + track * (len(s) - 1)


class Page:
    def __init__(self):
        self.px = bytearray(bytes(PAPER) * (W * W))

    def rect(self, x, y, w, h, color):
        x = int(x)
        y = int(y)
        w = int(w)
        h = int(h)
        if w <= 0 or h <= 0:
            return
        row = bytes(color) * w
        px = self.px
        for yy in range(y, y + h):
            o = (yy * W + x) * 3
            px[o:o + 3 * w] = row

    def spans_fill(self, spans, ox, oy, color):
        px = self.px
        c = bytes(color)
        for (yy, a, b) in spans:
            y = oy + yy
            if 0 <= y < W:
                o = (y * W + ox + a) * 3
                px[o:o + 3 * (b - a)] = c * (b - a)

    def poly(self, points, color):
        spans, y0 = _spans([points])
        self.spans_fill(spans, 0, 0, color)

    def circle(self, cx, cy, r, color):
        px = self.px
        c = bytes(color)
        r2 = r * r
        for dy in range(-r, r + 1):
            dx = int(math.sqrt(r2 - dy * dy))
            y = cy + dy
            if 0 <= y < W:
                o = (y * W + cx - dx) * 3
                px[o:o + 3 * (2 * dx + 1)] = c * (2 * dx + 1)

    def line(self, x1, y1, x2, y2, wdt, color):
        dx = x2 - x1
        dy = y2 - y1
        ln = math.hypot(dx, dy)
        if ln == 0:
            return
        nx = -dy / ln * wdt / 2.0
        ny = dx / ln * wdt / 2.0
        self.poly([(x1 + nx, y1 + ny), (x2 + nx, y2 + ny),
                   (x2 - nx, y2 - ny), (x1 - nx, y1 - ny)], color)


def draw_text(pg, x, y_base, s, face, size, color, track=0.0, tag=None):
    pen = float(x)
    glyphs_rec = []
    for ch in s:
        spans, y0, adv = _glyph(face, ch, size)
        if spans:
            pg.spans_fill(spans, int(round(pen)), int(round(y_base)) + y0, color)
        glyphs_rec.append((ch, pen, adv))
        pen += adv + track
    if tag is not None and os.environ.get("MAKEFUN_LAYOUT_DUMP"):
        _layout_log.append({
            "tag": tag, "text": s, "face": face, "size": size,
            "track": track, "x": float(x), "y_base": float(y_base),
            "glyphs": glyphs_rec,
        })
    return pen - track if s else pen


def wrap_text(s, face, size, track, maxw):
    words = s.split(" ")
    lines = []
    cur = ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_width(trial, face, size, track) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_block(pg, x, y_top, w, s, face, size, lh, color, track=0.0,
               max_lines=None, tag=None):
    lines = wrap_text(s, face, size, track, w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw_text(pg, x, y_top + size * 0.82 + i * lh, ln, face, size,
                  color, track, tag=tag)
    return len(lines) * lh


def draw_mixed(pg, x, y_top, w, parts, size, lh, track=0.0, tag=None):
    """parts: list of (text, face, color). Words wrap as one paragraph."""
    words = []
    for (txt, face, color) in parts:
        for i, wd in enumerate(txt.split(" ")):
            if wd:
                words.append((wd, face, color))
    space_w = text_width(" ", SANS, size)
    lines = []
    cur = []
    curw = 0.0
    for item in words:
        ww = text_width(item[0], item[1], size, track)
        add = ww if not cur else ww + space_w + track
        if cur and curw + add > w:
            lines.append(cur)
            cur = [item]
            curw = ww
        else:
            cur.append(item)
            curw += add
    if cur:
        lines.append(cur)
    for i, line_words in enumerate(lines):
        yb = y_top + size * 0.82 + i * lh
        pen = float(x)
        rec_text = []
        rec_glyphs = []
        for (wd, face, color) in line_words:
            if rec_text:
                rec_glyphs.append((" ", pen, space_w))
                pen += space_w + track
            wpen = pen
            for ch in wd:
                _sp, _y0, adv = _glyph(face, ch, size)
                rec_glyphs.append((ch, wpen, adv))
                wpen += adv + track
            draw_text(pg, pen, yb, wd, face, size, color, track)
            rec_text.append(wd)
            pen += text_width(wd, face, size, track)
        # (glyph records above use this line's tracking)
        if tag is not None and os.environ.get("MAKEFUN_LAYOUT_DUMP"):
            _layout_log.append({
                "tag": tag, "text": " ".join(rec_text), "face": "MIXED",
                "size": size, "track": track, "x": float(x),
                "y_base": yb, "glyphs": rec_glyphs,
            })
    return len(lines) * lh


def _avg2_int(a, b, n):
    m7, m1 = _masks(n)
    return ((a >> 1) & m7) + ((b >> 1) & m7) + (a & b & m1)


_M7 = {}
_M1 = {}


def _masks(n):
    if n not in _M7:
        _M7[n] = int.from_bytes(b"\x7f" * n, "big")
        _M1[n] = int.from_bytes(b"\x01" * n, "big")
    return _M7[n], _M1[n]


def downsample(px):
    """4096x4096 RGB bytearray -> 1024x1024 bytes, 4x4 box average."""
    rows = []
    stride = W * 3
    for y in range(W):
        row = bytes(px[y * stride:(y + 1) * stride])
        planes = []
        for c in range(3):
            pl = row[c::3]
            for _ in range(2):
                xi = int.from_bytes(pl, "big")
                # big-endian: byte i+1 sits at the next-lower significance,
                # so bringing it into lane i is a LEFT shift by 8 bits.
                sh = (xi << 8) & int.from_bytes(b"\xff" * len(pl), "big")
                avg = _avg2_int(xi, sh, len(pl))
                pl = avg.to_bytes(len(pl), "big")[0::2]
            planes.append(pl)
        out = bytearray(1024 * 3)
        out[0::3] = planes[0]
        out[1::3] = planes[1]
        out[2::3] = planes[2]
        rows.append(bytes(out))
    small = []
    for _ in range(2):
        nxt = []
        for i in range(0, len(rows), 2):
            a = int.from_bytes(rows[i], "big")
            b = int.from_bytes(rows[i + 1], "big")
            nxt.append(_avg2_int(a, b, len(rows[i])).to_bytes(
                len(rows[i]), "big"))
        rows = nxt
    return b"".join(rows)


def png_bytes(rgb, w, h):
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw += rgb[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", comp) + chunk(b"IEND", b""))


# ---------------------------------------------------------------------------
# Illustrations: flat shapes only, drawn from polygons, rects and circles.
# ---------------------------------------------------------------------------

def star(pg, cx, cy, r, color):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    pg.poly(pts, color)


def illus_lead(pg, x, y, w, h):
    pg.rect(x, y, w, h, SKY)
    pg.circle(x + w - 150, y + int(h * 0.30), int(h * 0.16), GOLD)
    # ground strip and facility blocks (all proportions of h)
    pg.rect(x, y + int(h * 0.72), w, int(h * 0.28), (196, 188, 168))
    pg.rect(x + 110, y + int(h * 0.42), 280, int(h * 0.30), (120, 116, 108))
    pg.rect(x + 430, y + int(h * 0.52), 180, int(h * 0.20), (134, 130, 120))
    pg.rect(x + 660, y + int(h * 0.30), 80, int(h * 0.42), (104, 100, 94))
    pg.poly([(x + 700, y + int(h * 0.30)), (x + 662, y + int(h * 0.44)),
             (x + 738, y + int(h * 0.44))], (90, 88, 84))
    # radar mast
    pg.line(x + 880, y + int(h * 0.95), x + 905, y + int(h * 0.25), 9,
            (96, 94, 90))
    pg.circle(x + 908, y + int(h * 0.22), 13, RED)
    # drone silhouette
    dx, dy = x + 300, y + int(h * 0.22)
    pg.poly([(dx - 60, dy + 12), (dx + 60, dy + 12), (dx + 36, dy + 30),
             (dx - 36, dy + 30)], INK)
    for sx in (-108, 108):
        pg.line(dx + sx * 0.55, dy + 18, dx + sx, dy - 6, 6, INK)
        pg.rect(dx + sx - 30, dy - 12, 60, 8, INK)
    pg.circle(dx, dy + 36, 8, RED)
    # smoke plume rising from the facility
    for (ox, oy, r) in [(470, 0.34, 0.10), (492, 0.24, 0.13),
                        (520, 0.13, 0.16)]:
        pg.circle(x + ox, y + int(h * oy), int(h * r), SMOKE)


def illus_city_smoke(pg, x, y, w, h):
    pg.rect(x, y, w, h, (206, 198, 182))
    heights = [0.52, 0.78, 0.62, 0.9, 0.55, 0.72, 0.46, 0.66]
    bw = w / len(heights)
    for i, hf in enumerate(heights):
        bh = int(h * hf)
        pg.rect(x + i * bw + 4, y + h - bh, bw - 8, bh, (110, 106, 100))
    for (ox, oy, r) in [(0.3, 0.2, 22), (0.36, 0.13, 30), (0.62, 0.16, 26)]:
        pg.circle(x + int(w * ox), y + int(h * oy), r, SMOKE)
    pg.circle(x + w - 60, y + 34, 22, GOLD)


def illus_flags(pg, x, y, w, h):
    pg.rect(x, y, w, h, (214, 206, 190))
    for i, fx in enumerate([0.3, 0.68]):
        px = x + int(w * fx)
        pg.rect(px, y + 16, 8, h - 32, (90, 86, 80))
        if i == 0:
            for s in range(5):
                pg.rect(px + 8, y + 22 + s * 13, 120, 7,
                        RED if s % 2 == 0 else WHITE)
            pg.rect(px + 8, y + 22, 52, 34, BLUE)
        else:
            pg.poly([(px + 8, y + 22), (px + 128, y + 40), (px + 8, y + 62)],
                    RED)
    pg.rect(x + int(w * 0.18), y + h - 30, int(w * 0.64), 14, (90, 86, 80))


def illus_virus(pg, x, y, w, h):
    pg.rect(x, y, w, h, (198, 214, 206))
    cx, cy = x + w // 2, y + h // 2
    r = max(12, int(min(w, h) * 0.20))
    for i in range(12):
        ang = i * math.pi / 6
        x2 = cx + int((r + r // 2) * math.cos(ang))
        y2 = cy + int((r + r // 2) * math.sin(ang))
        pg.line(cx, cy, x2, y2, max(4, r // 5), TEAL)
        pg.circle(x2, y2, max(5, r // 4), TEAL)
    pg.circle(cx, cy, r, TEAL)
    pg.circle(cx - r // 3, cy - r // 4, max(4, r // 4), (150, 190, 178))
    pg.circle(cx + r // 3, cy + r // 3, max(3, r // 5), (150, 190, 178))


def illus_storm(pg, x, y, w, h):
    pg.rect(x, y, w, h, (176, 188, 204))
    s = h / 150.0
    cy = y + int(h * 0.40)
    for (ox, r) in [(0.24, 44), (0.42, 58), (0.62, 52), (0.8, 40)]:
        pg.circle(x + int(w * ox), cy, max(8, int(r * s)), (96, 104, 118))
    pg.rect(x + int(w * 0.12), cy, int(w * 0.76), max(8, int(30 * s)),
            (96, 104, 118))
    for i in range(7):
        rx = x + int(w * (0.16 + i * 0.11))
        pg.line(rx, cy + int(40 * s), rx - int(14 * s), cy + int(78 * s),
                5, BLUE)
    pg.poly([(x + int(w * 0.55), cy + int(36 * s)),
             (x + int(w * 0.47), cy + int(84 * s)),
             (x + int(w * 0.56), cy + int(84 * s)),
             (x + int(w * 0.5), cy + int(118 * s)),
             (x + int(w * 0.66), cy + int(74 * s)),
             (x + int(w * 0.57), cy + int(74 * s))], GOLD)


def illus_bank(pg, x, y, w, h):
    pg.rect(x, y, w, h, (206, 210, 198))
    pg.poly([(x + 30, y + int(h * 0.36)), (x + w - 30, y + int(h * 0.36)),
             (x + w // 2, y + int(h * 0.05))], (120, 116, 104))
    colw = (w - 120) // 5
    for i in range(5):
        pg.rect(x + 60 + i * colw, y + int(h * 0.44), colw - 26,
                int(h * 0.38), (140, 136, 124))
    pg.rect(x + 30, y + int(h * 0.86), w - 60, int(h * 0.09),
            (120, 116, 104))
    pg.circle(x + w // 2, y + int(h * 0.22), max(7, int(h * 0.10)), GOLD)


def illus_stars_doc(pg, x, y, w, h):
    pg.rect(x, y, w, h, (188, 200, 220))
    cx, cy = x + int(w * 0.3), y + h // 2
    ring = int(h * 0.30)
    for i in range(12):
        ang = i * math.pi / 6
        star(pg, cx + int(ring * math.cos(ang)),
             cy + int(ring * math.sin(ang)), max(6, int(h * 0.085)), GOLD)
    pg.circle(cx, cy, max(7, int(h * 0.10)), BLUE)
    dx = x + int(w * 0.55)
    dh = int(h * 0.76)
    pg.rect(dx, y + int(h * 0.12), int(w * 0.36), dh, WHITE)
    step = max(8, (dh - 16) // 6)
    for i in range(5):
        pg.rect(dx + 16, y + int(h * 0.12) + 12 + i * step,
                int(w * 0.36) - 32, 6, (170, 166, 156))


def spot_sea(pg, x, y, w, h):
    pg.rect(x, y, w, h, (164, 192, 214))
    pg.rect(x, y + h - 26, w, 26, (120, 140, 130))
    for i in range(6):
        bx = x + 30 + i * 42
        pg.rect(bx, y + h - 44, 30, 18, (110, 106, 98))
        pg.rect(bx + 4, y + h - 56, 22, 12, (90, 86, 80))
    pg.poly([(x + w - 190, y + h - 30), (x + w - 60, y + h - 30),
             (x + w - 90, y + h - 58), (x + w - 170, y + h - 58)],
            (70, 74, 84))


def spot_bars(pg, x, y, w, h):
    pg.rect(x, y, w, h, FAINT)
    base = y + h - 16
    vals = [0.3, 0.45, 0.62, 0.95]
    bw = w // 6
    for i, v in enumerate(vals):
        bh = int((h - 34) * v)
        pg.rect(x + 26 + i * bw, base - bh, bw - 22, bh,
                RED if i == 3 else BLUE)
    pg.line(x + 20, base - int((h - 34) * 0.2), x + w - 24,
            base - int((h - 34) * 1.0), 7, INK)


def spot_rocket(pg, x, y, w, h):
    pg.rect(x, y, w, h, (44, 54, 92))
    for (ox, oy) in [(0.12, 0.2), (0.3, 0.6), (0.85, 0.25), (0.7, 0.7),
                     (0.5, 0.12), (0.92, 0.55)]:
        pg.circle(x + int(w * ox), y + int(h * oy), 4, WHITE)
    cx = x + w // 2
    pg.poly([(cx, y + 10), (cx + 26, y + 66), (cx + 26, y + h - 44),
             (cx - 26, y + h - 44), (cx - 26, y + 66)], WHITE)
    pg.circle(cx, y + 74, 12, BLUE)
    pg.poly([(cx - 26, y + h - 60), (cx - 48, y + h - 20),
             (cx - 26, y + h - 20)], RED)
    pg.poly([(cx + 26, y + h - 60), (cx + 48, y + h - 20),
             (cx + 26, y + h - 20)], RED)
    pg.poly([(cx - 12, y + h - 44), (cx + 12, y + h - 44),
             (cx, y + h - 8)], GOLD)


def spot_chart_up(pg, x, y, w, h):
    pg.rect(x, y, w, h, FAINT)
    pts = [(0.06, 0.78), (0.28, 0.62), (0.45, 0.7), (0.63, 0.42),
           (0.8, 0.3), (0.94, 0.12)]
    for i in range(len(pts) - 1):
        pg.line(x + int(w * pts[i][0]), y + int(h * pts[i][1]),
                x + int(w * pts[i + 1][0]), y + int(h * pts[i + 1][1]),
                8, RED)
    for (ox, oy) in pts:
        pg.circle(x + int(w * ox), y + int(h * oy), 7, RED)
    pg.poly([(x + int(w * 0.94), y + int(h * 0.12)),
             (x + int(w * 0.86), y + int(h * 0.14)),
             (x + int(w * 0.93), y + int(h * 0.24))], RED)


def _disc_in_box(pg, cx, cy, r, bx, by, bw, bh, color):
    """Filled disc clipped to a box. The Page primitives have no
    clipping, so a disc centred near an edge would otherwise spill
    out of its box; clip the disc polygon to the box before filling."""
    pts = [(cx + r * math.cos(i * math.pi / 32.0),
            cy + r * math.sin(i * math.pi / 32.0)) for i in range(64)]
    for axis, bound, sign in ((0, bx + bw - 1, 1), (0, bx, -1),
                              (1, by + bh - 1, 1), (1, by, -1)):
        if not pts:
            return
        out = []
        for i in range(len(pts)):
            cur = pts[i]
            prev = pts[i - 1]
            cin = (cur[axis] - bound) * sign <= 0
            pin = (prev[axis] - bound) * sign <= 0
            if cin != pin:
                t = (bound - prev[axis]) / (cur[axis] - prev[axis])
                out.append((prev[0] + (cur[0] - prev[0]) * t,
                            prev[1] + (cur[1] - prev[1]) * t))
            if cin:
                out.append(cur)
        pts = out
    if pts:
        pg.poly(pts, color)


def spot_orbit(pg, x, y, w, h):
    pg.rect(x, y, w, h, (40, 50, 86))
    # earth: only the top cap of the circle is visible at the bottom edge
    _disc_in_box(pg, x + int(w * 0.30), y + h + int(h * 0.18),
                 int(h * 0.44), x, y, w, h, BLUE)
    _disc_in_box(pg, x + int(w * 0.30), y + h + int(h * 0.18),
                 int(h * 0.34), x, y, w, h, (90, 130, 170))
    # orbit ring of dots around a centre inside the box
    cx, cy = x + int(w * 0.46), y + int(h * 0.46)
    for i in range(28):
        ang = i * math.pi / 14
        pg.circle(cx + int(w * 0.40 * math.cos(ang)),
                  cy + int(h * 0.34 * math.sin(ang)), 4, GOLD)
    sx, sy = x + int(w * 0.70), y + int(h * 0.28)
    pg.rect(sx - 16, sy - 12, 32, 24, WHITE)
    pg.rect(sx - 52, sy - 8, 30, 16, SKY)
    pg.rect(sx + 22, sy - 8, 30, 16, SKY)


def spot_quake(pg, x, y, w, h):
    pg.rect(x, y, w, h, FAINT)
    mid = y + h // 2
    pts = [(0.03, 0.5), (0.2, 0.5), (0.3, 0.16), (0.4, 0.84), (0.5, 0.3),
           (0.58, 0.62), (0.68, 0.5), (0.97, 0.5)]
    for i in range(len(pts) - 1):
        pg.line(x + int(w * pts[i][0]), y + int(h * pts[i][1]),
                x + int(w * pts[i + 1][0]), y + int(h * pts[i + 1][1]),
                7, RED)
    pg.line(x + 10, mid, x + w - 10, mid, 3, GRAY)


def spot_field(pg, x, y, w, h):
    pg.rect(x, y, w, h, GREEN)
    for i in range(1, 6):
        pg.rect(x + i * w // 6, y + 8, 4, h - 16, WHITE)
    pg.circle(x + w // 2, y + h // 2, 26, WHITE)
    pg.circle(x + w // 2, y + h // 2, 20, GREEN)
    pg.poly([(x + int(w * 0.2), y + h // 2 - 10), (x + int(w * 0.32),
             y + h // 2), (x + int(w * 0.2), y + h // 2 + 10)],
            (140, 84, 40))


def spot_market(pg, x, y, w, h):
    pg.rect(x, y, w, h, FAINT)
    base = y + h - 14
    for i, v in enumerate([0.55, 0.4, 0.62, 0.35, 0.5]):
        bx = x + 24 + i * (w // 5)
        bh = int((h - 30) * v)
        pg.rect(bx, base - bh, 16, bh, BLUE if i % 2 else TEAL)
        pg.line(bx + 8, base - bh - 8, bx + 8, base - bh + 4, 4,
                BLUE if i % 2 else TEAL)
    pg.line(x + 16, y + int(h * 0.3), x + w - 20, y + int(h * 0.52), 6, RED)


# ---------------------------------------------------------------------------
# Page content. Every fact below is from the verified fact memo for
# 27 November 2026; nothing is added beyond it.
# ---------------------------------------------------------------------------

LEAD = {
    "num": 1, "place": "KUWAIT", "cat": "CONFLICT", "tag": "ON RECORD",
    "head": "Drone strike kills two Italian engineers in Kuwait",
    "summ": ("An Iranian-made drone hit a Rheinmetall-linked air-defence "
             "site, Kuwait and Italy said; a Kuwaiti and a Pakistani worker "
             "were also wounded. Tehran denied any role, called the strike "
             "a false-flag operation and offered to help investigate."),
    "src": "Reuters / CNN / Washington Post",
}

TOP_WIDE = [
    {
        "num": 2, "place": "GAZA", "cat": "CONFLICT", "tag": "ON RECORD",
        "head": "Hamas pledges faction talks after latest Gaza strikes",
        "summ": ("Al-Hayya would consult other factions on a response; "
                 "medics said at least 10 were killed."),
        "src": "Reuters / BBC", "illus": illus_city_smoke,
    },
    {
        "num": 3, "place": "WASHINGTON", "cat": "DIPLOMACY", "tag": "REPORTED",
        "head": "Trump says he urged Putin to halt attacks in Europe",
        "summ": ("He pressed Putin at their 19 November Shenzhen meeting "
                 "to stop attacks across Europe."),
        "src": "Reuters / Arab News / NHK", "illus": illus_flags,
    },
]

TOP_COL = [
    {
        "num": 4, "place": "DR CONGO", "cat": "HEALTH", "tag": "ON RECORD",
        "head": "Ebola cases pass 12,000 in Congo",
        "summ": "12,021 cases, 5,904 dead; no vaccine for this strain.",
        "src": "AP / Reuters", "illus": illus_virus,
    },
    {
        "num": 5, "place": "US EAST", "cat": "WEATHER", "tag": "ON RECORD",
        "head": "Storm cuts power to 900,000 homes",
        "summ": "400 flights cancelled, 2,000 delayed; parade put back.",
        "src": "AP / AFP", "illus": illus_storm,
    },
    {
        "num": 6, "place": "FRANKFURT", "cat": "FINANCE", "tag": "ON RECORD",
        "head": "De Cos lined up to lead the ECB",
        "summ": "First Spaniard in the job; succeeds Lagarde Feb 2027.",
        "src": "European Council / Reuters", "illus": illus_bank,
    },
    {
        "num": 7, "place": "BRUSSELS", "cat": "POLITICS", "tag": "REPORTED",
        "head": "EU split over €45bn Ukraine loan",
        "summ": "Slovakia, Hungary, Czechia block the loan in Brussels.",
        "src": "The Guardian / Politico", "illus": illus_stars_doc,
    },
]

MIDS = [
    {
        "num": 8, "place": "FUJIAN", "cat": "SECURITY", "tag": "REPORTED",
        "head": "Landing tactic tested",
        "summ": "Causeway of linked ships seen off Taiwan.",
        "src": "Reuters", "illus": spot_sea,
    },
    {
        "num": 9, "place": "TOKYO", "cat": "ECONOMY", "tag": "ON RECORD",
        "head": "Tokyo CPI up 2.9%",
        "summ": "16-month high fuels BoJ rate-rise bets.",
        "src": "Reuters", "illus": spot_bars,
    },
    {
        "num": 10, "place": "TEXAS", "cat": "TECH", "tag": "ON RECORD",
        "head": "SpaceX shares for children",
        "summ": "Two shares per US child; worth $18bn.",
        "src": "Reuters", "illus": spot_rocket,
    },
    {
        "num": 11, "place": "SHANGHAI", "cat": "MARKETS", "tag": "ON RECORD",
        "head": "Shanghai +3%, STAR +12%",
        "summ": "Beijing backs dividends and buybacks.",
        "src": "Reuters / Xinhua", "illus": spot_chart_up,
    },
    {
        "num": 12, "place": "FLORIDA", "cat": "SPACE", "tag": "REPORTED",
        "head": "1m satellites approved",
        "summ": "US clears SpaceX orbital data centres.",
        "src": "AP reports", "illus": spot_orbit,
    },
    {
        "num": 13, "place": "CHICHIJIMA", "cat": "DISASTER", "tag": "ON RECORD",
        "head": "M5.5 quake at 04:33 JST",
        "summ": "Depth 30 km; no tsunami threat.",
        "src": "JMA / Kyodo", "illus": spot_quake,
    },
    {
        "num": 15, "place": "BUFFALO", "cat": "SPORT", "tag": "REPORTED",
        "head": "Bills edge Chiefs 13-10",
        "summ": "Late field goal settles it.",
        "src": "Brief Daily", "illus": spot_field,
    },
]

BRIEFS = [
    (14, "TOKYO", "REPORTED", "Nikkei +0.7%, Brent $96",
     "Asia steadies; dollar index 103.8.", "Reuters"),
    (16, "KYIV", "ON RECORD", "155 drones overnight",
     "110 downed or jammed; 27 sites hit.", "Ukr. Air Force"),
    (17, "KYIV", "CLAIM", "Zelensky warns of offensive",
     "Large Russian attack seen within days.", "Reuters"),
    (18, "RIGA", "REPORTED", "Drone enters Latvian airspace",
     "Army says the incursion was brief.", "Reuters"),
    (19, "ANKARA", "REPORTED", "Mecca defence pact ratified",
     "Deal with Pakistan and Saudi Arabia.", "Reuters"),
    (20, "LONDON", "ON RECORD", "UK contacts 100,000 ex-soldiers",
     "Reserve letters; army now 73,000.", "BBC"),
    (21, "ISLAMABAD", "REPORTED", "Pakistan to host defence talks",
     "Talks under Saudi-Turkey pact.", "WRAL"),
    (22, "CANBERRA", "ON RECORD", "Canberra sanctions IRGC pair",
     "Accused of antisemitic attack plots.", "Reuters"),
    (23, "SEOUL", "REPORTED", "Six North Koreans sent home",
     "Rescued crew returned; a seventh stayed.", "Reuters"),
    (24, "WELLINGTON", "REPORTED", "NZ coalition one seat short",
     "Centrist party holds the balance.", "Arab News"),
    (25, "MANILA", "REPORTED", "Duterte: resignation ruled out",
     "VP holds firm amid impeachment trial.", "Arab News"),
    (26, "MADRID", "REPORTED", "Spain votes Sunday",
     "PP 31%, PSOE 30%, Vox 18%; PP-Vox only majority.", "Reuters"),
    (27, "BUENOS AIRES", "ON RECORD", "Print-funding of state banned",
     "Central bank barred from funding state.", "Manila Times"),
    (28, "BRASILIA", "REPORTED", "Lula names Trabuco finance chief",
     "Bradesco chair, 75, starts Jan 2027.", "Reuters"),
    (29, "BISSAU", "REPORTED", "Guinea-Bissau polls to 2028",
     "Vote delayed two years after takeover.", "Reuters"),
    (30, "HANOI", "ON RECORD", "CPTPP opens to three more",
     "Talks for UAE, Indonesia, Philippines.", "Reuters"),
    (31, "TEHRAN", "REPORTED", "Iran warns Seoul on Gulf",
     "Araghchi: foreign forces raise tension.", "Reuters"),
    (32, "MOMBASA", "REPORTED", "Cult leader guilty of terror",
     "Mackenzie serves 200 years: Shakahola.", "Reuters"),
    (33, "KHARTOUM", "ON RECORD", "Hunger to worsen: 16 hotspots",
     "FAO/WFP warn of famine risk in Africa.", "Reuters"),
    (34, "GENEVA", "ON RECORD", "Sea trade growth to hit zero",
     "UNCTAD: flat 2026 after 12.3bn tonnes.", "UNCTAD"),
    (35, "SANTA CLARA", "REPORTED", "Trump: Huang no threat",
     "S&P watch on Nvidia; hearing 3 Dec.", "Reuters"),
    (36, "WALLDORF", "REPORTED", "SAP may cut 10,000 jobs",
     "Bloomberg: AI-led restructuring planned.", "Reuters"),
    (37, "DHAKA", "REPORTED", "$254m orders leave Bangladesh",
     "Brands shifted work; losses over $400m.", "Reuters"),
    (38, "SEATTLE", "REPORTED", "Amazon staff plan strike action",
     "Black Friday protests in 20+ countries.", "NMH"),
    (39, "BOGOR", "REPORTED", "Flooded gold mine kills 13",
     "Search resumes at illegal West Java pit.", "Manila Times"),
    (40, "HONG KONG", "REPORTED", "Hong Kong defends memorial",
     "Mourning space protected; 168 died.", "HKFP"),
]

NUMBERS = [
    ("12,021", "Ebola cases confirmed in DR Congo"),
    ("5,904", "Ebola deaths in DR Congo"),
    ("155", "drones in Russia's overnight attack"),
    ("€45bn", "EU loan for Ukraine left in dispute"),
    ("900,000+", "US homes and firms without power"),
    ("100,000", "UK ex-soldiers contacted by the army"),
    ("$254m", "orders shifted out of Bangladesh"),
    ("+2.9%", "Tokyo core CPI, year on year"),
    ("1,000,000", "orbital data satellites approved"),
    ("M5.5", "quake near Chichijima, 04:33 JST"),
]

CHIPS = [("ASIA", 12), ("EUROPE", 9), ("N. AMERICA", 6), ("MID EAST", 4),
         ("AFRICA", 4), ("S. AMERICA", 2), ("OCEANIA", 2), ("WORLD", 1)]

TIMELINE = ("04:33 JST Chichijima quake M5.5  •  08:00 Kyiv: 155 drones "
            "counted  •  14:00 Kuwait (26th): air-defence site struck  "
            "•  23:50 Brussels (26th): De Cos named for ECB")

MAP_ROWS = [
    "          ##                                        ####  #######                                     ",
    "   ##    ######        ##  #             ###       #################################################    ",
    "  #############       ########          ###########################################################     ",
    "  #############        ################  ######################################################       ",
    "   ##########          ################################################  ##################           ",
    "    ########            ##############################  ###############################  ##           ",
    "     ######              ######################### ####################################               ",
    "      ####                #####################  ##################################                   ",
    "      ###                  ##################   ################################                    ",
    "       ##                   ################     ##########  ########  ######                       ",
    "       #                     ##############       ########## ########## #####                       ",
    "                              ############         #######################                          ",
    "                               ##########           ####################                            ",
    "                                ########             #################                              ",
    "                                 ######               ###############                               ",
    "                                  ####                 #############                                ",
    "                                  ###                   ###########                                 ",
    "                                  ##                     #########                                  ",
    "                                  #                       ########                                  ",
    "                                                           ######                                   ",
    "                                                            ####                                    ",
    "                                                            ###                                     ",
    "                                                            ##                                      ",
    "                                                            #                                       ",
]

PINS = [
    (1, 47.97, 29.38), (2, 34.27, 31.42), (3, -77.04, 38.90),
    (4, 22.9, -2.5), (5, -74.0, 40.7), (6, 8.68, 50.11), (7, 4.35, 50.85),
    (8, 118.1, 24.9), (9, 139.69, 35.69), (10, -97.16, 25.99),
    (11, 121.47, 31.23), (12, -80.65, 28.57), (13, 142.21, 27.09),
    (14, 138.0, 36.8), (15, -78.88, 42.89), (16, 30.52, 50.45),
    (17, 32.5, 49.6), (18, 24.75, 56.95), (19, 32.86, 39.93),
    (20, -0.13, 51.51), (21, 73.14, 33.73), (22, 149.13, -35.28),
    (23, 126.98, 37.57), (24, 174.78, -41.29), (25, 120.98, 14.60),
    (26, -3.70, 40.42), (27, -58.44, -34.61), (28, -47.93, -15.79),
    (29, -15.18, 11.86), (30, 105.85, 21.03), (31, 51.39, 35.69),
    (32, 39.66, -4.05), (33, 32.56, 15.60), (34, 6.14, 46.20),
    (35, -122.03, 37.37), (36, 8.64, 49.30), (37, 90.41, 23.81),
    (38, -122.34, 47.61), (39, 106.79, -6.60), (40, 114.17, 22.32),
]


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

M = 96
CW = W - 2 * M
COLW = 940
GUT = 48


def col_x(i):
    return M + i * (COLW + GUT)


def meta_line(pg, x, y_base, art, w=COLW):
    left = "%d · %s — %s" % (art["num"], art["place"], art["cat"])
    draw_text(pg, x, y_base, left, SANS_B, 46, GRAY)
    tag = art["tag"]
    tw = text_width(tag, SANS_B, 46)
    draw_text(pg, x + w - tw, y_base, tag, SANS_B, 46,
              RED if tag == "CLAIM" else TEAL)


def src_line(pg, x, y_base, art):
    draw_text(pg, x, y_base, "Source: " + art["src"], SANS, 46, GRAY,
              track=2.0)


def draw_lead(pg, x, y, w):
    art = LEAD
    pg.rect(x, y, w, 10, RED)
    meta_line(pg, x, y + 66, art, w)
    illus_lead(pg, x, y + 88, w, 120)
    cy = y + 88 + 120 + 16
    cy += draw_block(pg, x, cy, w, art["head"], SERIF_B, 106, 122, INK,
                     tag="headline")
    cy += 6
    cy += draw_block(pg, x, cy, w, art["summ"], SANS, 62, 76, INK,
                     track=5.0, tag="summary")
    src_line(pg, x, cy + 46, art)
    return cy + 58 - y


def draw_wide_top(pg, x, y, w, art):
    tx = x + 454
    tw = w - 454
    head_lines = len(wrap_text(art["head"], SERIF_B, 84, 0.0, tw))
    summ_lines = len(wrap_text(art["summ"], SANS, 58, 5.0, tw))
    height = 84 + head_lines * 94 + 6 + summ_lines * 62 + 58
    pg.rect(x, y, w, 8, INK)
    art["illus"](pg, x, y + 20, 430, height - 40)
    meta_line(pg, tx, y + 62, art, tw)
    cy = y + 84
    cy += draw_block(pg, tx, cy, tw, art["head"], SERIF_B, 84, 94, INK,
                     tag="headline")
    cy += 6
    cy += draw_block(pg, tx, cy, tw, art["summ"], SANS, 58, 62, INK,
                     track=5.0, tag="summary")
    src_line(pg, tx, cy + 44, art)
    return height


def draw_col_top(pg, x, y, w, art):
    pg.rect(x, y, w, 8, INK)
    art["illus"](pg, x, y + 14, w, 96)
    meta_line(pg, x, y + 160, art, w)
    cy = y + 174
    cy += draw_block(pg, x, cy, w, art["head"], SERIF_B, 82, 90, INK,
                     tag="headline")
    cy += 2
    cy += draw_block(pg, x, cy, w, art["summ"], SANS, 56, 62, INK,
                     track=5.0, tag="summary")
    src_line(pg, x, cy + 42, art)
    return cy + 52 - y


def draw_mid(pg, x, y, art):
    tx = x + 274
    tw = COLW - 274
    head_lines = len(wrap_text(art["head"], SERIF_B, 72, 0.0, tw))
    summ_lines = len(wrap_text(art["summ"], SANS, 50, 5.0, tw))
    height = 54 + head_lines * 78 + 2 + summ_lines * 52 + 12
    pg.rect(x, y, COLW, 4, FAINT)
    art["illus"](pg, x, y + 14, 250, height - 28)
    left = "%d · %s · %s" % (art["num"], art["place"], art["src"])
    draw_text(pg, tx, y + 40, left, SANS_B, 40, GRAY)
    tag = art["tag"]
    tag_w = text_width(tag, SANS_B, 40)
    tag_color = RED if tag == "CLAIM" else TEAL
    if text_width(left, SANS_B, 40) + 16 + tag_w <= tw:
        # same spot as the top cards' meta line: tag right-aligned
        draw_text(pg, tx + tw - tag_w, y + 40, tag, SANS_B, 40, tag_color)
    else:
        # the meta line is full, so the tag goes right-aligned on the
        # headline's last line instead of colliding with the meta text
        base = y + 54 + 72 * 0.82 + (head_lines - 1) * 78
        draw_text(pg, tx + tw - tag_w, base, tag, SANS_B, 40, tag_color)
    cy = y + 54
    cy += draw_block(pg, tx, cy, tw, art["head"], SERIF_B, 72, 78, INK,
                     tag="headline")
    cy += 2
    draw_block(pg, tx, cy, tw, art["summ"], SANS, 50, 52, INK,
               track=5.0, tag="summary")
    return height


def draw_brief(pg, x, y, b):
    num, place, tag, head, summ, src = b
    parts = [
        ("%d · %s · " % (num, place), SANS_B, INK),
        (tag, SANS_B, RED if tag == "CLAIM" else TEAL),
        (" — %s." % head, SANS_B, INK),
        (" %s" % summ, SANS, INK),
        (" (%s)" % src, SANS, GRAY),
    ]
    h = draw_mixed(pg, x, y, COLW, parts, 40, 38, track=6.0, tag="brief")
    return h + 4


def draw_map_block(pg, x, y):
    draw_text(pg, x, y + 50, "WHERE THE STORIES HAPPEN", SANS_B, 52, INK)
    my = y + 66
    mh = 196
    rows = MAP_ROWS
    rh = mh / len(rows)
    for r, row in enumerate(rows):
        row = (row + " " * 100)[:100]
        for c, ch in enumerate(row):
            if ch == "#":
                pg.rect(x + c * COLW / 100.0, my + r * rh, 7, 7,
                        (158, 152, 140))
    for (num, lon, lat) in PINS:
        px = x + (lon + 180.0) / 360.0 * COLW
        py = my + (75.0 - lat) / 135.0 * mh
        pg.circle(int(px), int(py), 17, RED)
        label = str(num)
        tw = text_width(label, SANS_B, 26)
        draw_text(pg, px - tw / 2, py + 9, label, SANS_B, 26, WHITE)
    cy = my + mh + 14
    cy += draw_block(pg, x, cy, COLW,
                     "Pins carry the story numbers. ON RECORD = official "
                     "· REPORTED = agency · CLAIM = one side's account.",
                     SANS, 38, 46, GRAY, track=3.0, tag="footer")
    return cy - y


def draw_numbers_block(pg, x, y):
    draw_text(pg, x, y + 50, "THE DAY IN NUMBERS", SANS_B, 52, RED)
    cy = y + 66
    for (num, label) in NUMBERS:
        draw_text(pg, x, cy + 42, num, SANS_B, 44, INK)
        lw = text_width(num, SANS_B, 44)
        draw_text(pg, x + lw + 18, cy + 42, label, SANS, 40, GRAY)
        cy += 36
    return cy - y


def build_page():
    pg = Page()
    # Header
    pg.rect(M, 48, CW, 14, INK)
    pg.rect(M, 74, CW, 4, INK)
    kick = "ONE DAY • ONE PAGE • THE WHOLE WORLD"
    kw = text_width(kick, SANS_B, 54)
    draw_text(pg, (W - kw) / 2, 148, kick, SANS_B, 54, RED)
    title = "THE WORLD LEDGER"
    twd = text_width(title, SERIF_B, 260)
    draw_text(pg, (W - twd) / 2, 420, title, SERIF_B, 260, INK)
    pg.rect(M, 452, CW, 3, INK)
    date = "FRIDAY 27 NOVEMBER 2026"
    dw = text_width(date, SANS_B, 96)
    draw_text(pg, (W - dw) / 2, 556, date, SANS_B, 96, INK)
    draw_text(pg, M, 556, "VOL. I — No. 27", SANS, 52, GRAY)
    right = "40 STORIES · ONE PAGE"
    rw = text_width(right, SANS, 52)
    draw_text(pg, W - M - rw, 556, right, SANS, 52, GRAY)
    pg.rect(M, 582, CW, 3, INK)
    chipw = (CW - 7 * 14) // 8
    for i, (name, count) in enumerate(CHIPS):
        cx = M + i * (chipw + 14)
        pg.rect(cx, 600, chipw, 76, FAINT)
        label = "%s %d" % (name, count)
        lw = text_width(label, SANS_B, 52)
        draw_text(pg, cx + (chipw - lw) / 2, 654, label, SANS_B, 52, INK)
    draw_text(pg, M, 736, "AROUND THE CLOCK", SANS_B, 50, RED)
    lw = text_width("AROUND THE CLOCK", SANS_B, 50)
    draw_text(pg, M + lw + 26, 736, TIMELINE, SANS, 46, GRAY)
    # Band A: lead + two wide tops
    y = 752
    lead_h = draw_lead(pg, M, y, COLW * 2 + GUT)
    wy = y
    for art in TOP_WIDE:
        wy += draw_wide_top(pg, col_x(2), wy, COLW * 2 + GUT, art) + 14
    band_b = max(y + lead_h, wy) + 18
    # Band B: four column tops
    maxh = 0
    for i, art in enumerate(TOP_COL):
        maxh = max(maxh, draw_col_top(pg, col_x(i), band_b, COLW, art))
    flow = band_b + maxh + 24
    # Flow columns
    columns = [
        [("mid", MIDS[0]), ("mid", MIDS[1]),
         ("brief", 0), ("brief", 1), ("brief", 2), ("brief", 3),
         ("brief", 4), ("brief", 5), ("brief", 6), ("brief", 14)],
        [("mid", MIDS[2]), ("mid", MIDS[3]),
         ("brief", 7), ("brief", 8), ("brief", 9), ("brief", 10),
         ("brief", 11), ("brief", 12), ("brief", 13)],
        [("mid", MIDS[4]), ("mid", MIDS[5]), ("map", None),
         ("brief", 15), ("brief", 16), ("brief", 17), ("brief", 18)],
        [("mid", MIDS[6]), ("numbers", None),
         ("brief", 19), ("brief", 20), ("brief", 21), ("brief", 22),
         ("brief", 23), ("brief", 24), ("brief", 25)],

    ]
    bottom = flow
    for ci, items in enumerate(columns):
        cy = flow
        for (kind, payload) in items:
            if kind == "mid":
                cy += draw_mid(pg, col_x(ci), cy, payload) + 10
            elif kind == "brief":
                cy += draw_brief(pg, col_x(ci), cy, BRIEFS[payload]) + 2
            elif kind == "map":
                cy += draw_map_block(pg, col_x(ci), cy) + 12
            elif kind == "numbers":
                cy += draw_numbers_block(pg, col_x(ci), cy) + 12
        bottom = max(bottom, cy)
    # Footer
    fy = 3968
    pg.rect(M, fy, CW, 4, INK)
    draw_block(pg, M, fy + 14, CW,
               "DATE CHECK — All 40 stories happened, or were first "
               "reported, on Friday 27 November 2026 in at least one time "
               "zone. Held back as earlier-day news: the USTR tariff "
               "proposal (25 Nov), the grain-ship attack off Odesa "
               "(25-26 Nov) and the EU perfume-cartel fine (25 Nov).",
               SANS, 44, 52, GRAY, track=6.0, tag="footer")
    return pg, bottom


def main():
    pg, _bottom = build_page()
    small = downsample(pg.px)
    data = png_bytes(small, 1024, 1024)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)
    dump = os.environ.get("MAKEFUN_LAYOUT_DUMP")
    if dump:
        with open(dump, "w") as f:
            json.dump(_layout_log, f)


if __name__ == "__main__":
    main()
