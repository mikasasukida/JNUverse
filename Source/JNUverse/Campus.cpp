#include "Campus.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "Engine/World.h"
#include "Engine/Engine.h"
#include "Engine/DirectionalLight.h"
#include "Engine/SkyLight.h"
#include "Components/SkyLightComponent.h"
#include "Components/LightComponent.h"
#include "Components/SkyAtmosphereComponent.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "ProceduralMeshComponent.h"
#include "Misc/FileHelper.h"
IMPLEMENT_PRIMARY_GAME_MODULE(FDefaultGameModuleImpl,JNUverse,"JNUverse");
ACampusWalker::ACampusWalker(){
 PrimaryActorTick.bCanEverTick=true;
 auto Cam=CreateDefaultSubobject<UCameraComponent>(TEXT("Eye"));
 Cam->SetupAttachment(RootComponent);
 Cam->SetRelativeLocation(FVector(0,0,70));
 Cam->bUsePawnControlRotation=true;
 GetCharacterMovement()->BrakingDecelerationFlying=8000;
}
void ACampusWalker::View(int I){
 if(!Controller)return;
 // Metres, north/east/up. Bridge centre and library forecourt use campus_axis.world.
 const FVector P[]={FVector(-650,360,710), FVector(-9.139,-19.269,4.645),
                    FVector(31.753,-81.940,1.2), FVector(345,-312,1.2)};
 GetCharacterMovement()->StopMovementImmediately();
 GetCharacterMovement()->SetMovementMode(I?MOVE_Walking:MOVE_Flying);
 SetActorLocation(P[I]*100,false,nullptr,ETeleportType::TeleportPhysics);
 Controller->SetControlRotation(I?FRotator(0, I==3?0:-24,0):FRotator(-43,-27,0));
}
void ACampusWalker::Tick(float Dt){
 Super::Tick(Dt);
 auto PC=Cast<APlayerController>(Controller);
 if(!PC)return;
 if(FParse::Param(FCommandLine::Get(),TEXT("JNUCheck"))){
 static int Frame=0;
 Frame++;
 if(Frame%90==0){
 int Stage=Frame/90-1;
 UE_LOG(LogTemp,Display,TEXT("JNU check %d z=%.1f mode=%d"),Stage,GetActorLocation().Z,int(GetCharacterMovement()->MovementMode));
 if(Stage==0||Stage==1)FScreenshotRequest::RequestScreenshot(false);
 if(Stage==3)FPlatformMisc::RequestExit(false);
 }
 if(Frame==100||Frame==190||Frame==280)View(Frame/90);
 }
 auto Down=[PC](FKey K){return PC->IsInputKeyDown(K)?1.f:0.f;};
 auto Hit=[PC](FKey K){return PC->WasInputKeyJustPressed(K);};
 if(Hit(EKeys::One)||GetActorLocation().Z<-500)View(0);
 if(Hit(EKeys::Two))View(1);
 if(Hit(EKeys::Three))View(2);
 if(Hit(EKeys::Four))View(3);
 auto M=GetCharacterMovement();
 if(Hit(EKeys::F)) M->SetMovementMode(M->IsFlying()?MOVE_Falling:MOVE_Flying);
 bool Fly=M->IsFlying();
 M->MaxFlySpeed=Down(EKeys::LeftShift)?22000:5500;
 M->MaxAcceleration=Fly?45000:2400;
 M->MaxWalkSpeed=Down(EKeys::LeftShift)?1050:460;
 float X,Y; PC->GetInputMouseDelta(X,Y);
 auto R=PC->GetControlRotation();
 R.Yaw+=X*.14; R.Pitch=FMath::Clamp(FRotator::NormalizeAxis(R.Pitch)+Y*.14,-88.,88.);
 PC->SetControlRotation(R);
 if(!Fly)R.Pitch=0;
 AddMovementInput(R.Vector(),Down(EKeys::W)-Down(EKeys::S));
 AddMovementInput(FRotationMatrix(R).GetUnitAxis(EAxis::Y),Down(EKeys::D)-Down(EKeys::A));
 if(Fly)AddMovementInput(FVector::UpVector,Down(EKeys::E)-Down(EKeys::Q));
 if(GEngine)GEngine->AddOnScreenDebugMessage(81,1,FColor::White,TEXT("JNU   /   PANYU    +    2024 PLAN     |     1  Aerial    2-4  Walk    F  Fly / Land    Q E  Vertical    Shift  Fast"));
}
ACampusMode::ACampusMode(){DefaultPawnClass=ACampusWalker::StaticClass();}
void ACampusMode::BeginPlay(){
 Super::BeginPlay();
 auto W=GetWorld();
 auto Sun=W->SpawnActor<ADirectionalLight>();
 Sun->GetLightComponent()->SetMobility(EComponentMobility::Movable);
 Sun->SetActorRotation(FRotator(-47,32,0));
 Sun->GetLightComponent()->SetIntensity(3.3f);
 W->SpawnActor<ASkyAtmosphere>();
 auto Sky=W->SpawnActor<ASkyLight>()->GetLightComponent();
 Sky->SetMobility(EComponentMobility::Movable);
 Sky->SetIntensity(1.6f); Sky->RecaptureSky();
 TArray<FString> Lines;
 FFileHelper::LoadFileToStringArray(Lines,*(FPaths::ProjectDir()/TEXT("Data/scene.txt")));
 auto Base=LoadObject<UMaterialInterface>(nullptr,TEXT("/Engine/BasicShapes/BasicShapeMaterial.BasicShapeMaterial"));
 int Count=0;
 for(auto& Line:Lines){
 TArray<FString> V; Line.ParseIntoArrayWS(V);
 if(V.Num()<10)continue;
 auto A=W->SpawnActor<AActor>();
 auto C=NewObject<UProceduralMeshComponent>(A);
 A->SetRootComponent(C); C->RegisterComponent();
 TArray<FVector> P,N; TArray<int32> T;
 for(int i=1;i+8<V.Num();i+=9){
 int k=P.Num();
 for(int j=i;j<i+9;j+=3)P.Add(FVector(FCString::Atod(*V[j]),FCString::Atod(*V[j+1]),FCString::Atod(*V[j+2]))*100);
 FVector Norm=FVector::CrossProduct(P[k+1]-P[k],P[k+2]-P[k]).GetSafeNormal();
 for(int j=0;j<3;j++){N.Add(Norm);T.Add(k+2-j);}
 Count++;
 }
 C->CreateMeshSection(0,P,T,N,TArray<FVector2D>(),TArray<FColor>(),TArray<FProcMeshTangent>(),true);
 C->SetCollisionProfileName(TEXT("BlockAll"));
 auto Mat=UMaterialInstanceDynamic::Create(Base,C);
 if(Mat){Mat->SetVectorParameterValue(TEXT("Color"),FLinearColor::FromSRGBColor(FColor::FromHex(V[0])));C->SetMaterial(0,Mat);}
 }
 auto PC=W->GetFirstPlayerController();
 if(PC)if(auto Walker=Cast<ACampusWalker>(PC->GetPawn()))Walker->View(0);
 UE_LOG(LogTemp,Display,TEXT("JNU scene: %d triangles, pawn=%d"),Count,PC&&PC->GetPawn()?1:0);
}

