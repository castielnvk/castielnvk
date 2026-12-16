import sys
D='F0 M0,-150 H110 A150,150 0 0 1 110,150 H0 Z M62,-88 H110 A88,88 0 0 1 110,88 H62 Z'
G1='<LinearGradientBrush StartPoint="0,0" EndPoint="1,1"><GradientStop Color="#46E8D2" Offset="0"/><GradientStop Color="#14AFB4" Offset="0.5"/><GradientStop Color="#0A5F80" Offset="1"/></LinearGradientBrush>'
G2='<LinearGradientBrush StartPoint="0,0" EndPoint="1,1"><GradientStop Color="#B9F6EC" Offset="0"/><GradientStop Color="#3FD9C6" Offset="1"/></LinearGradientBrush>'
BAR='<LinearGradientBrush StartPoint="0,0" EndPoint="1,0"><GradientStop Color="#0A6C88" Offset="0"/><GradientStop Color="#063A50" Offset="1"/></LinearGradientBrush>'
BARM='<LinearGradientBrush StartPoint="0,0" EndPoint="1,0"><GradientStop Color="#E6FCF8" Offset="0"/><GradientStop Color="#B9F6EC" Offset="1"/></LinearGradientBrush>'
HEAD='''<UserControl xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml" Width="1920" Height="1080">
<!-- Dərdə Dərman · Araz Radio — vMix başlıq şablonu. Lazım olan şrift: Plus Jakarta Sans (Sriftler qovluğu). -->
<Canvas Width="1920" Height="1080">
'''
FOOT='</Canvas>\n</UserControl>\n'
FONT='FontFamily="Plus Jakarta Sans ExtraBold, Plus Jakarta Sans"'
FONT2='FontFamily="Plus Jakarta Sans SemiBold, Plus Jakarta Sans"'
SH='<Border.Effect><DropShadowEffect BlurRadius="20" ShadowDepth="6" Direction="270" Color="#021E2B" Opacity="0.45"/></Border.Effect>'
def dd(right,left,k=0.1188):
    def fill(b):return b if b.startswith('<') else f'<SolidColorBrush Color="{b}"/>'
    return f'''<Canvas Width="0" Height="0" HorizontalAlignment="Center" VerticalAlignment="Center">
 <Canvas.RenderTransform><TransformGroup><RotateTransform Angle="-40"/><ScaleTransform ScaleX="{k}" ScaleY="{k}"/></TransformGroup></Canvas.RenderTransform>
 <Path Data="{D}"><Path.Fill>{fill(right)}</Path.Fill><Path.RenderTransform><TranslateTransform X="13"/></Path.RenderTransform></Path>
 <Path Data="{D}"><Path.Fill>{fill(left)}</Path.Fill><Path.RenderTransform><TransformGroup><ScaleTransform ScaleX="-1"/><TranslateTransform X="-13"/></TransformGroup></Path.RenderTransform></Path>
</Canvas>'''
def lt(dark,name_id,name,role_id,role):
    bg=BAR if dark else BARM; circ='<SolidColorBrush Color="#E6FCF8"/>' if dark else G1
    sym=dd(G1,G2) if dark else dd('#FFFFFF','#BDF5EC')
    c1,c2=('#FFFFFF','#7FF0DE') if dark else ('#0B3C4D','#12A5B0')
    return HEAD+f'''<Border Canvas.Left="120" Canvas.Top="850" Height="128" CornerRadius="64" Padding="0,0,70,0">
 <Border.Background>{bg}</Border.Background>{SH}
 <StackPanel Orientation="Horizontal">
  <Grid Width="128" Height="128">
   <Ellipse Width="96" Height="96"><Ellipse.Fill>{circ}</Ellipse.Fill></Ellipse>
   {sym}
  </Grid>
  <StackPanel VerticalAlignment="Center" Margin="14,0,0,4">
   <TextBlock x:Name="{name_id}" Text="{name}" {FONT} FontWeight="ExtraBold" FontSize="48" Foreground="{c1}"/>
   <TextBlock x:Name="{role_id}" Text="{role}" {FONT2} FontWeight="SemiBold" FontSize="30" Foreground="{c2}" Margin="0,2,0,0"/>
  </StackPanel>
 </StackPanel>
</Border>
'''+FOOT
def movzu():
    return HEAD+f'''<Border Canvas.Left="120" Canvas.Top="900" Height="104" CornerRadius="52" Padding="0,0,44,0">
 <Border.Background>{BAR}</Border.Background>{SH}
 <StackPanel Orientation="Horizontal">
  <Border Height="104" CornerRadius="52" Padding="40,0,40,0"><Border.Background>{G1}</Border.Background>
   <TextBlock Text="Mövzu" {FONT} FontWeight="ExtraBold" FontSize="32" Foreground="#FFFFFF" VerticalAlignment="Center"/></Border>
  <TextBlock x:Name="Movzu" Text="Yuxusuzluq: niyə yata bilmirik?" {FONT} FontWeight="Bold" FontSize="42" Foreground="#FFFFFF" VerticalAlignment="Center" Margin="40,0,0,4"/>
 </StackPanel>
</Border>
'''+FOOT
open('aparici_alt_yazi.xaml','w',encoding='utf-8').write(lt(1,'Ad','Aytən Səfərova','Vezife','Aparıcı'))
open('qonaq_alt_yazi.xaml','w',encoding='utf-8').write(lt(0,'Ad','Dr. Leyla Məmmədova','Vezife','Nevroloq'))
open('movzu_zolagi.xaml','w',encoding='utf-8').write(movzu())
