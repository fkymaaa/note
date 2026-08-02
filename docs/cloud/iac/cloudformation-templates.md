---
title: CloudFormation テンプレート
---

# CloudFormation テンプレート

CloudFormation テンプレートで、何をどこへ書けば要件を満たせるかを整理するページ。

## まず押さえたいテンプレート構造

- `Parameters`: 環境ごとに変えたい値を書く
- `Resources`: 実際に作る AWS リソースを書く
- `Outputs`: 作成後に参照したい値を書く

## 基本形

```yaml
AWSTemplateFormatVersion: "2010-09-09"
Description: Sample template

Parameters:
  ProjectName:
    Type: String

Resources:
  SampleResource:
    Type: AWS::Service::Resource
    Properties: {}

Outputs:
  SampleOutput:
    Value: !Ref SampleResource
```

## サービスごとにどこを書くか

- `VPC`
  `Resources` に `AWS::EC2::VPC` と `AWS::EC2::Subnet`
- `Security Group`
  `Resources` に `AWS::EC2::SecurityGroup`
- `EC2`
  `Resources` に `AWS::EC2::Instance`
  `Parameters` に `InstanceType` や `ImageId` を置くと流用しやすい
- `S3`
  `Resources` に `AWS::S3::Bucket`
  バージョニングや暗号化は `Properties` に書く
- `IAM Role`
  `Resources` に `AWS::IAM::Role`
  信頼ポリシーは `AssumeRolePolicyDocument` に書く

## VPC を作りたいとき

```yaml
Resources:
  MainVpc:
    Type: AWS::EC2::VPC
    Properties:
      CidrBlock: 10.0.0.0/16

  PublicSubnetA:
    Type: AWS::EC2::Subnet
    Properties:
      VpcId: !Ref MainVpc
      CidrBlock: 10.0.1.0/24
      AvailabilityZone: ap-northeast-1a
```

見るポイント:

- `Type` が `AWS::EC2::VPC` か
- Subnet が VPC を `!Ref` しているか

## Security Group を作りたいとき

```yaml
Resources:
  WebSecurityGroup:
    Type: AWS::EC2::SecurityGroup
    Properties:
      GroupDescription: Allow HTTP and HTTPS
      VpcId: !Ref MainVpc
      SecurityGroupIngress:
        - IpProtocol: tcp
          FromPort: 80
          ToPort: 80
          CidrIp: 0.0.0.0/0
        - IpProtocol: tcp
          FromPort: 443
          ToPort: 443
          CidrIp: 0.0.0.0/0
```

見るポイント:

- `VpcId` を忘れない
- Ingress は `SecurityGroupIngress` に書く

## EC2 を作りたいとき

```yaml
Parameters:
  ImageId:
    Type: String
  InstanceType:
    Type: String
    Default: t3.micro

Resources:
  WebInstance:
    Type: AWS::EC2::Instance
    Properties:
      ImageId: !Ref ImageId
      InstanceType: !Ref InstanceType
      SubnetId: !Ref PublicSubnetA
      SecurityGroupIds:
        - !Ref WebSecurityGroup
```

見るポイント:

- `ImageId` と `InstanceType` は `Parameters` 化すると使い回しやすい
- Subnet と Security Group を参照できているか

## S3 を作りたいとき

```yaml
Resources:
  LogsBucket:
    Type: AWS::S3::Bucket
    Properties:
      VersioningConfiguration:
        Status: Enabled
```

見るポイント:

- バケット本体は `AWS::S3::Bucket`
- バージョニング、暗号化、ライフサイクルは `Properties` に追加する

## IAM Role を作りたいとき

```yaml
Resources:
  Ec2Role:
    Type: AWS::IAM::Role
    Properties:
      AssumeRolePolicyDocument:
        Version: "2012-10-17"
        Statement:
          - Effect: Allow
            Principal:
              Service:
                - ec2.amazonaws.com
            Action:
              - sts:AssumeRole
```

見るポイント:

- `AssumeRolePolicyDocument` が信頼ポリシー
- 何に assume させるかを `Principal` に書く

## Outputs でよく返すもの

```yaml
Outputs:
  VpcId:
    Value: !Ref MainVpc

  PublicSubnetId:
    Value: !Ref PublicSubnetA

  InstanceId:
    Value: !Ref WebInstance

  BucketName:
    Value: !Ref LogsBucket
```

## どう育てるか

- Parameters で最小限の差分だけ受ける
- まずは単体リソースの基本形を作る
- 使うたびに Outputs やタグを整える

## まず揃えたい雛形

- VPC と Subnet の最小構成
- EC2 と Security Group
- 暗号化付き S3
- IAM Role と AssumeRolePolicy

## 公式ドキュメント

- CloudFormation template anatomy:
  <https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-anatomy.html>
- CloudFormation StackSets:
  <https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html>
- CloudFormation resource and property reference:
  <https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html>

## メモ

- 実際のテンプレートは、使ったものから順に育てる方針でよい
- CloudFormation は YAML が長くなりやすいので、まずは短い雛形から残したい
- 個別サービスの要件は、まず `Type` と `Properties` のどこを見るかが分かればかなり追いやすくなる
