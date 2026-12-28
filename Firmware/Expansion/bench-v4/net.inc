#define ETHX ETH1
/* 48 MHz HCLK / 62. Use the hardware Clause 22 controller for both directions.
   Bits 17:16 of an error return distinguish an absent responder / timeout. */
#define BADMD 0x20000u
static u32 phy=32;
static int mdfree(void){
 u32 t=now();
 while(ETHX->MACMDIOAR & ETH_MACMDIOAR_MB){
  if(now()-t>3){M[116]++;return 0;}
 }
 return 1;
}
static u32 mdread(u32 a,u32 r){
 if(a>=32 || r>=32 || !mdfree())return BADMD;
 ETHX->MACMDIOAR=(a<<ETH_MACMDIOAR_PA_Pos)|(r<<ETH_MACMDIOAR_RDA_Pos)|
                  (1u<<ETH_MACMDIOAR_CR_Pos)|(3u<<ETH_MACMDIOAR_GOC_Pos)|ETH_MACMDIOAR_MB;
 if(!mdfree())return BADMD;
 return ETHX->MACMDIODR&ETH_MACMDIODR_MD;
}
static int mdwrite(u32 a,u32 r,u32 val){
 if(a>=32 || r>=32 || !mdfree())return 0;
 ETHX->MACMDIODR=val&ETH_MACMDIODR_MD;
 ETHX->MACMDIOAR=(a<<ETH_MACMDIOAR_PA_Pos)|(r<<ETH_MACMDIOAR_RDA_Pos)|
                  (1u<<ETH_MACMDIOAR_CR_Pos)|(1u<<ETH_MACMDIOAR_GOC_Pos)|ETH_MACMDIOAR_MB;
 return mdfree();
}
static void phyread(void){
 M[25]=mdread(phy,1); /* read twice for latched link status */
 M[26]=mdread(phy,1); M[27]=mdread(phy,31);
 M[28]=mdread(phy,0); M[29]=mdread(phy,5);
 M[30]=mdread(phy,4); M[31]=mdread(phy,18);
}
static int is8742(u32 a){
 u32 h=mdread(a,2),l=mdread(a,3);
 return h==7 && (l&0xfff0u)==0xc130u && l<=0xffff;
}
static void phyinit(void){
 /* LAN8742A PHYAD0 is on one strap. Never program an unidentified device. */
 phy=32; M[24]=phy; M[117]++;
 for(u32 a=0;a<2;a++){
  M[107+2*a]=mdread(a,2);M[108+2*a]=mdread(a,3);
  if(M[107+2*a]==7 && (M[108+2*a]&0xfff0u)==0xc130u && is8742(a)){
   phy=a;M[24]=a;break;
  }
 }
 if(phy>=2)return;
 /* Before configuration: preserve BMCR, status, IDs, ANAR and strap snapshot. */
 M[32]=mdread(phy,0); M[33]=mdread(phy,1);
 M[34]=mdread(phy,2); M[35]=mdread(phy,3);
 M[36]=mdread(phy,4); M[50]=mdread(phy,18); M[63]=mdread(phy,31);
 /* Advertise 10/100, half and full duplex. No pause. Restart once per init. */
 if(M[32]>=0xffff || (M[32]&0x8000) ||
    !mdwrite(phy,4,0x01e1) || (mdread(phy,4)&0x1ff)!=0x1e1 ||
    !mdwrite(phy,0,0x1200)){
   M[118]++;phy=32;M[24]=phy;return;
 }
 phyread();
}
static void updatephy(void){
 if(M[64]&1)return;
 if(phy>=2){phyinit();return;}
 phyread();
 if(M[26]>=0xffff || M[27]>=0xffff || M[28]>=0xffff ||
   !(M[28]&0x1000)){
   phy=32;M[24]=phy;M[119]++;
 }
}
static void eth_setup(void){
 ms(50); /* leave strap pins alone while the PHY finishes reset */
 RCC->APB3ENR|=RCC_APB3ENR_SBSEN;(void)RCC->APB3ENR;
 RCC->CCIPR3&=~RCC_CCIPR3_ETH1REFCLKSEL;
 SBS->PMCR=(SBS->PMCR&~SBS_PMCR_ETH1_SEL_PHY)|SBS_PMCR_ETH1_SEL_PHY_2;
 M[65]=SBS->PMCR;
 cfg(GPIOA,1,2,0,3,0,10);cfg(GPIOC,4,2,0,3,0,12);
 cfg(GPIOC,5,2,0,3,0,13);cfg(GPIOD,1,2,0,3,0,10);
 cfg(GPIOB,12,2,0,3,0,10);cfg(GPIOB,13,2,0,3,0,10);cfg(GPIOB,15,2,0,3,0,10);
 cfg(GPIOC,1,2,0,3,0,10);cfg(GPIOE,12,2,1,3,0,10);
 RCC->AHB1ENR|=RCC_AHB1ENR_ETH1EN|RCC_AHB1ENR_ETH1TXEN|RCC_AHB1ENR_ETH1RXEN;
 (void)RCC->AHB1ENR;
 RCC->AHB1RSTR|=RCC_AHB1RSTR_ETH1RST;__DSB(); RCC->AHB1RSTR&=~RCC_AHB1RSTR_ETH1RST;
 __DSB();ms(2);M[66]=ETHX->MACVR;
 ETHX->DMAMR|=ETH_DMAMR_SWR;
 u32 t=now();while((ETHX->DMAMR&1)&&(now()-t<50)){}
 M[64]=ETHX->DMAMR;
 M[67]=RCC->AHB1ENR;
}
/* One untagged IPv4 peer on an isolated Ethernet cable. No routing or DHCP. */
#define NR 8
#define NT 4
#define SZ 1536
typedef struct {volatile u32 w[4];} desc;
static desc rx[NR] __attribute__((aligned(32))),td[NT] __attribute__((aligned(32)));
static u8 rbuf[NR][SZ] __attribute__((aligned(32))),tbuf[NT][SZ] __attribute__((aligned(32)));
static u32 ri,ti,lastctl,laststat;
static const u8 mac[6]={2,0xc5,0xa3,0,0,0x20}, ip[4]={192,168,0,32},host[4]={192,168,0,3};
static void cp(u8 *dst,const u8 *src,u32 len){while(len--)*dst++=*src++;}
static int eq(const u8 *a,const u8 *b,u32 len){while(len--)if(*a++!=*b++)return 0;return 1;}
static u32 rd(const u8 *a){return ((u32)a[0]<<8)|a[1];}
static void wr(u8 *a,u32 n){a[0]=n>>8;a[1]=n;}
static u16 sum(const u8 *a,u32 n){
 u32 v=0;while(n>=2){v+=rd(a);n-=2;a+=2;}if(n)v+=(u32)*a<<8;
 while(v>>16)v=(v&65535)+(v>>16);
 return (u16)~v;
}
static void rearm(u32 i){
 rx[i].w[0]=(u32)rbuf[i];rx[i].w[1]=rx[i].w[2]=0;__DMB();
 rx[i].w[3]=0x81000000u;__DSB();
}
static void transmit(u8 *a,u32 n){
 while(n<60)a[n++]=0;
 desc *d=td+ti;
 d->w[0]=(u32)a;d->w[1]=0;d->w[2]=n;__DMB();d->w[3]=0xb0000000u|n;
 __DSB();ti=(ti+1)%NT;
 ETHX->DMACTXDTPR=(u32)&td[ti]; M[71]++;
}
static void arp(int reply,const u8 *r){
 u8 *a=tbuf[ti];
 if(td[ti].w[3]&B(31)){M[78]++;return;}
 for(int i=0;i<6;i++)a[i]=reply?r[6+i]:255;
 cp(a+6,mac,6);wr(a+12,0x806);wr(a+14,1);wr(a+16,0x800);wr(a+18,0x604);wr(a+20,reply?2:1);
 cp(a+22,mac,6);cp(a+28,ip,4);for(int i=0;i<6;i++)a[32+i]=reply?r[22+i]:0;
 cp(a+38,host,4);transmit(a,42);M[reply?72:73]++;
}
static __attribute__((noinline)) void handle(u8 *r,u32 n){
 if(n<42||n>SZ)return;
 M[70]++;M[77]=rd(r+12);
 if(rd(r+12)==0x806 && rd(r+14)==1 && rd(r+16)==0x800 && rd(r+18)==0x604 && eq(r+28,host,4) && eq(r+38,ip,4)){
   if(rd(r+20)==1)arp(1,r);
   if(rd(r+20)==2)M[74]++;
   return;
 }
 if(!eq(r,mac,6)||rd(r+12)!=0x800||r[14]!=0x45||r[23]!=1||!eq(r+26,host,4)||!eq(r+30,ip,4))return;
 u32 len=rd(r+16);if(len+14>n||len<28||len>1500||(rd(r+20)&0x3fff)||rd(r+34)!=0x800)return;
 if(sum(r+14,20)||sum(r+34,len-20)){M[79]++;return;}
 M[75]++;
 if(td[ti].w[3]&B(31)){M[78]++;return;}
 u8 *a=tbuf[ti];cp(a,r,len+14);
 cp(a,r+6,6);cp(a+6,mac,6);cp(a+26,ip,4);cp(a+30,host,4);
 a[22]=64;wr(a+24,0);wr(a+24,sum(a+14,20));a[34]=0;
 wr(a+36,0);wr(a+36,sum(a+34,len-20));transmit(a,len+14);M[76]++;
}
static void setmode(void){
 u32 s=M[27],ctl=0;
 /* Discard stale status while renegotiating. Realtek is an auto-negotiating peer. */
 if(phy<2 && M[26]<0xffff && (M[26]&0x24)==0x24 &&
    s<0xffff && (s&0x1000) && ((s&12)==4 || (s&12)==8)){
   ctl=((s&8)?100:10)|((s&16)?256:0);
 }
 if(ctl!=lastctl){
   ETHX->MACCR &= ~(ETH_MACCR_TE|ETH_MACCR_RE); __DSB();
   if(ctl)ETHX->MACCR=(((ctl&255)==100)?ETH_MACCR_FES:0)|
      ((ctl&256)?ETH_MACCR_DM:0)|ETH_MACCR_TE|ETH_MACCR_RE;
   lastctl=ctl; M[68]=ctl; M[112]++;
   if(ctl && !M[113])M[113]=now();
 }
}
static void netinit(void){
 eth_setup();if(M[64]&1)return;
 phyinit();
 ETHX->MACA0HR=0x80002000u;ETHX->MACA0LR=0x00a3c502u;
 ETHX->MACPFR=0;ETHX->MTLTXQOMR|=ETH_MTLTXQOMR_TSF;ETHX->MTLRXQOMR|=ETH_MTLRXQOMR_RSF;
 ETHX->DMACCR=0;
 ETHX->DMACRXCR=(8u<<16)|(SZ<<1);ETHX->DMACTXCR=8u<<16;
 for(u32 i=0;i<NR;i++)rearm(i);
 ETHX->DMACTXDLAR=(u32)td; ETHX->DMACTXRLR=NT-1;ETHX->DMACTXDTPR=(u32)td;
 ETHX->DMACRXDLAR=(u32)rx; ETHX->DMACRXRLR=NR-1; ETHX->DMACRXDTPR=(u32)&rx[NR-1];
 __DSB();setmode();ETHX->DMACTXCR|=1;ETHX->DMACRXCR|=1;__DSB();
}
static void netloop(void){
 if(M[64]&1)return;
 if(!(rx[ri].w[3]&B(31))){
   __DMB();u32 st=rx[ri].w[3];M[69]=st;
   if((st&0x70008000)==0x30000000)handle(rbuf[ri],st&0x7fff);
   else {M[80]++;M[81]=st;}
   rearm(ri);ETHX->DMACRXDTPR=(u32)&rx[ri];ri=(ri+1)%NR;
 }
 if(M[134] && lastctl){M[134]=0;arp(0,0);}
 if(now()-laststat>100){
  laststat=now();setmode();M[82]=ETHX->DMACSR;M[83]=ETHX->DMADSR;
  M[84]=ETHX->TX_PACKET_COUNT_GOOD;M[85]=ETHX->RX_CRC_ERROR_PACKETS;
  M[86]=ETHX->RX_UNICAST_PACKETS_GOOD;M[87]=ETHX->RX_ALIGNMENT_ERROR_PACKETS;
  M[88]=ETHX->DMACCATXDR;M[89]=ETHX->DMACCARXDR;
  M[90]=ETHX->MACCR;M[91]=ETHX->MACDR;
  M[92]=td[(ti+NT-1)%NT].w[3]; M[93]=ETHX->MTLRXQDR;M[94]=ETHX->MTLTXQDR;
  M[95]=ETHX->MACRXTXSR;
 }
}
