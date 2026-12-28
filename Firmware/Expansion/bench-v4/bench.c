#include "stm32c5a3xx.h"
#include <stdint.h>
typedef uint32_t u32;
typedef uint16_t u16;
typedef uint8_t u8;
#define B(n) (1u<<(n))
#define M ((volatile u32*)0x20038000u)
#define OUT ((volatile u8*)0x20039000u)
#define IN ((volatile u8*)0x2003a000u)
#define BUILD 0x04
#define HZ 48000000u
#define UART USART3
extern u32 _sb,_eb,_sd,_ed,_ld;
void reset(void);
static void fault(void){ M[4]=SCB->CFSR; M[5]=SCB->HFSR; M[6]=__get_IPSR(); M[7]=SCB->BFAR; while(1)__NOP(); }
static void seri(void){
 u32 s=UART->ISR;
 if(s&USART_ISR_RXNE){
    u8 b=UART->RDR; u32 i=M[16];
    OUT[i&4095u]=b; M[16]=i+1;
 }
 if(s&15){ M[17]++; M[18]=s; UART->ICR=15; }
}
static void systick(void){ M[1]++; }
__attribute__((section(".vectors"),used)) const uintptr_t vectors[16+128]={
 [0]=0x20040000u,[1]=(uintptr_t)reset,[2 ... 14]=(uintptr_t)fault,[15]=(uintptr_t)systick,[16+USART3_IRQn]=(uintptr_t)seri
};
static u32 now(void){return M[1];}
static void ms(u32 t){u32 a=now();while(now()-a<t)__NOP();}
static void cfg(GPIO_TypeDef *p,u32 n,u32 m,u32 pu,u32 speed,u32 od,u32 af){
 u32 i=n*2, j=(n&7)*4;
 p->OTYPER=(p->OTYPER&~B(n))|(od<<n);
 p->PUPDR=(p->PUPDR&~(3u<<i))|(pu<<i);
 p->OSPEEDR=(p->OSPEEDR&~(3u<<i))|(speed<<i);
 p->AFR[n/8]=(p->AFR[n/8]&~(15u<<j))|(af<<j);
 p->MODER=(p->MODER&~(3u<<i))|(m<<i);
}
static void tx(u8 x){
 u32 a=now();while(!(UART->ISR&USART_ISR_TXE)){if(now()-a>10){M[19]++;return;}}
 UART->TDR=x; M[20]++;
}
static void uartinit(u32 baud){
 RCC->APB1LENR|=RCC_APB1LENR_USART3EN;(void)RCC->APB1LENR;
 cfg(GPIOB,4,2,1,1,0,11); cfg(GPIOB,3,2,1,1,0,11);
 UART->CR1=0; UART->BRR=(HZ+baud/2)/baud;
 UART->ICR=0x1fu;
 UART->CR1=USART_CR1_TE|USART_CR1_RE|USART_CR1_UE|USART_CR1_RXNEIE;
 NVIC_EnableIRQ(USART3_IRQn);M[21]=baud;
}
static void lights(u32 n){
 GPIOA->BSRR=(n&1)?B(5):B(21);
 GPIOE->BSRR=((n&2)?B(16):1)|((n&4)?B(17):2);
 for(int i=0;i<160;i++)__NOP();
 M[2]=n;M[3]=((GPIOA->IDR>>5)&1)|(((~GPIOE->IDR)&3)<<1);
 M[8+n]=M[3]|0xa500;
}
static void ledsinit(void){
 GPIOA->BRR=B(5); GPIOE->BSRR=3;
 cfg(GPIOA,5,1,0,0,0,0);cfg(GPIOE,0,1,0,0,0,0);cfg(GPIOE,1,1,0,0,0,0);
}
#include "net.inc"
static void commands(void){
 u32 cmd=M[128]; if(!cmd)return;
 if(cmd==1) {u32 length=M[129]; if(length<=4096)for(u32 i=0;i<length;i++)tx(IN[i]);}
 if(cmd==2) {M[16]=M[17]=M[18]=M[20]=0;}
 if(cmd==3 && M[129]>=9600 && M[129]<=921600)uartinit(M[129]);
 if(cmd==4) {GPIOB->BSRR=B(5);GPIOD->BSRR=B(7);
    cfg(GPIOB,5,1,0,0,1,0);cfg(GPIOD,7,1,0,0,1,0);
    GPIOB->BRR=B(5); if(M[129]==1)GPIOD->BRR=B(7);
    ms(100); GPIOB->BSRR=B(5);ms(150);GPIOD->BSRR=B(7);}
 if(cmd==5){M[130]=mdread(phy,M[129]&31);}
 M[131]++; M[128]=0;
}
__attribute__((noinline)) static void worker(void){
 RCC->AHB2ENR|=31; (void)RCC->AHB2ENR;
 ledsinit(); uartinit(115200);
 netinit();M[132]=0;
 u32 last=0,led=99;
 for(;;){
   commands();
   u32 t=now();
   if(t-last>=200){last=t;updatephy();}
   const u8 pat[5]={1,2,4,7,0};
   u32 req=M[132];
   u32 v=(req&256)?req&7:pat[(t/1200)%5];
   if(v!=led){lights(v);led=v;}
   netloop();M[23]++;
 }
}
void reset(void){
 __disable_irq();
 SCB->VTOR=0x08000000u;
 for(u32 *i=&_sb;i<&_eb;) *i++=0;
 for(u32 *i=&_sd,*j=&_ld;i<&_ed;) *i++=*j++;
 for(u32 i=0;i<512;i++)M[i]=0;
 M[0]=0xC5A30000u|BUILD;
 M[22]=RCC->CFGR1;
 SysTick_Config(HZ/1000);__enable_irq();
 worker();fault();
}
